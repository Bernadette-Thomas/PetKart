from django.shortcuts import render,HttpResponse,redirect
from django.views import View 
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import Product,Cart,Order
from django.db.models import Q
import random
import razorpay
from django.core.mail import send_mail
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Order
from .models import address

# Create your views here.

def edit(request,recid):
    print("Id to be editied:",recid)
    return HttpResponse("Edit operation: "+ recid)

def addition(request, x,y):
    z=int(x)+int(y)
    print("Addition is:",z)
    return HttpResponse("Addition is:"+str(z))

class SimpleView(View):
    def get(self, request):
        return HttpResponse("Hello from class based views!!")

def hello(request):
    context={}      #empty dictionary
    context['greet']="Good eve, we are learning DTL"
    context['x']=10
    context['y']=20
    context['l']=[10,20,30,40,50]
    context['products']= [
        {'id':1,'name':'Samsung','cat':'Mobile','price':15000},
        {'id':2,'name':'Jeans','cat':'Clothes','price':800},
        {'id':3,'name':'Woodland','cat':'Shoes','price':3500},
        {'id':4,'name':'Vivo','cat':'Mobile','price':1600},
        ]
    
    return render(request, 'hello.html', context)

#----------- petstore application starts----------

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def home(request):
    context={}
    p=Product.objects.filter(is_active=True)
    print(p)
    context['products']=p
    return render(request,'index.html',context) 
from .models import address

import re

def register(request):
    if request.method == 'POST':
        uname = request.POST['uname']
        unum = request.POST['unum']   
        uadd = request.POST['uadd']
        upass = request.POST['upass']
        ucpass = request.POST['ucpass']
        context = {}

        # Empty field check
        if uname == "" or upass == "" or ucpass == "" or uadd == "" or unum == "":
            context['errmsg'] = "Fields cannot be empty!!"
            return render(request, 'register.html', context)

        # Contact number validation (must start with 9, 8, or 7 and be 10 digits)
        if not re.match(r'^[987]\d{9}$', unum):
            context['errmsg'] = "Contact must be 10 digits and start with 9, 8, or 7!"
            return render(request, 'register.html', context)

        # Password match check
        elif upass != ucpass:
            context['errmsg'] = "Passwords do not match!"
            return render(request, 'register.html', context)

        # User already exists check
        try:
            u = User.objects.create(username=uname, email=uname)
            u.set_password(upass)
            u.save()
            addr = address(uid=u, add=uadd, contact=unum)
            addr.save()
            context['success'] = "User created successfully, Please Login!"
            return render(request, 'register.html', context)
        except Exception:
            context['errmsg'] = "User with same user name already exists!!"
            return render(request, 'register.html', context)

    else:
        return render(request, 'register.html')

    
def user_login(request):
    if request.method=='POST':
        uname=request.POST['uname']
        upass=request.POST['upass']
        context={}
        if uname=="" or upass=="":
            context['errmsg']="Fields cannot be empty!!"
            return render(request,'login.html',context)
        else:
            u=authenticate(username=uname,password=upass)
            if u is not None:
                login(request,u)
                return redirect('/')
            else:
                context['errmsg']="Invalid Username and Password!!"
                return render(request,'login.html',context)
            
    else:
        return render(request,'login.html')
    
def user_logout(request):
    logout(request)
    return redirect('/') 

def catfilter(request,cv):
    q1=Q(is_active=True)
    q2=Q(cat=cv)
    p=Product.objects.filter(q1 & q2)
    context={}
    context['products']=p
    return render(request,'index.html',context)

def sort(request,sv):
    if sv == '0':
        col='price'
    else:
        col='-price'
    p=Product.objects.filter(is_active=True).order_by(col)
    context={}
    context['products']=p
    return render(request,'index.html',context)

def range(request):
    min=request.GET['min']
    max=request.GET['max']
    q1=Q(price__gte=min)
    q2=Q(price__lte=max)
    q3=Q(is_active=True)
    p=Product.objects.filter(q1 & q2 & q3)
    context={}
    context['products']=p
    return render(request,'index.html',context)

def product_details(request,pid):
    p=Product.objects.filter(id=pid)
    print(p)
    context={}
    context['products']=p
    return render(request,'product_details.html',context)

def addtocart(request,pid):
    if request.user.is_authenticated:
        userid=request.user.id
        u=User.objects.filter(id=userid)        
        p=Product.objects.filter(id=pid) 
        q1=Q(uid=u[0])  
        q2=Q(pid=p[0]) 
        c=Cart.objects.filter(q1 & q2) 
        n=len(c)  
        context={}
        if n==1:
            context['msg']="Product already Exist in Cart!!"
        else:
            c=Cart.objects.create(uid=u[0], pid=p[0])
            c.save()
            context['success']="Product Added successfully to cart !!"
        context['products']=p
        return render(request,'product_details.html',context) 
    else:
        return redirect('/login') 
    
    
def viewcart(request):
    c=Cart.objects.filter(uid=request.user.id)
    np=len(c)
    s=0
    for x in c:
        s=s+x.pid.price* x.qty
    context={}
    context['n']=np 
    context['total']=s
    context['data']=c 
    return render(request,'cart.html',context)

def remove(request,cid):
    c=Cart.objects.filter(id=cid)
    c.delete()
    return redirect('/viewcart')

def updateqty(request, qv, cid):
    try:
        cart_item = Cart.objects.get(id=cid)  
        if qv == '1':
            cart_item.qty += 1  
        elif cart_item.qty > 1:  
            cart_item.qty -= 1 
        
        cart_item.save()  
    except Cart.DoesNotExist:
        pass

    return redirect('/viewcart')

def placeorder(request):
    c=Cart.objects.filter(uid=request.user.id)
    # if not o.exists():
    #     return redirect('/')
    print(c)
    oid=random.randrange(1000,9999)
    print(oid)
    for x in c:
        o=Order.objects.create(order_id=oid,pid=x.pid,uid=x.uid,qty=x.qty)
        o.save()
        x.delete() 
    o=Order.objects.filter(uid=request.user.id)
    np=len(o)   
    s=0
    for x in o:
        s=s+x.pid.price* x.qty     
    context={}
    context['n']=np
    context['total']=s
    context['data']=o
    return render(request,'placeorder.html',context)

def removeprod(request,cid):
    item=Order.objects.filter(id=cid)
    item.delete()
    return redirect('/placeorder') 


def makepayment(request):
    o = Order.objects.filter(uid=request.user.id)
    if not o.exists():
        return redirect('/')

    s = 0
    oid = None
    for x in o:
        s += x.pid.price * x.qty
        oid = x.order_id

    if not oid:
        oid = "EKART_NOID"

    client = razorpay.Client(auth=("rzp_test_pjmfONoAV5hhRJ", "2qLFlWxOv0vaA1jxWEEHwbcA"))

    data = {
        "amount": int(s * 100),
        "currency": "INR",
        "receipt": oid
    }

    payment = client.order.create(data=data)

    user = request.user
    saved_address = address.objects.filter(uid=user).last()

    contact = saved_address.contact if saved_address and saved_address.contact else "9000090000"
    user_address = saved_address.add if saved_address and saved_address.add else "Not provided"

    context = {
        'data': payment,
        'user': user,
        'saved_address': saved_address,
        'contact': contact,
        'user_address': user_address,
    }

    return render(request, 'pay.html', context)

@login_required
def checkout(request):
    user = request.user
    try:
        saved_address = address.objects.filter(uid=user).last()
    except address.DoesNotExist:
        saved_address = None

    return render(request, {
        'user': user,
        'saved_address': saved_address
    })
 

@login_required
def sendusermail(request):
    username = request.user.email

    user_orders = Order.objects.filter(uid=request.user)
    msg = "🐾PETKART- ORDER DETAILS. \n \n Your 🛒order has been placed successfully✅. Thank you for shopping with us!.\n \n📌 Your order details are:\n \n"
    for order in user_orders:
        msg += order.pid.name + " x " + str(order.qty) + "\n"

    send_mail(
        "Petkart order placed successfully",
        msg,
        "shine.berna005@gmail.com",
        [username],
        fail_silently=False,
    )

    user_orders.delete()

    return render(request, "mail.html")




# views.py

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Author
import re
from .models import Task  

def User_register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        terms = request.POST.get('terms')

        if not username or not email or not password or not confirm_password:
            messages.error(request, 'All fields are required.')
            return redirect('register')

        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_pattern, email):
            messages.error(request, 'Invalid email format.')
            return redirect('register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register')

        if not terms:
            messages.error(request, 'You must agree to the terms and conditions.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('register')

        # Create user and author
        user = User.objects.create_user(username=username, email=email, password=password)
        Author.objects.create(user=user)

        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')

    return render(request, 'signup.html')

def login_view(request):
    return render(request, 'login.html')
