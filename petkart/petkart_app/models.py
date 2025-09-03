from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    CAT=((1,'Dog Food'),(2,'Cat Food'),(3,'Toys'),(4,'Pharmacy'),(5,'Grooming'),(6,'Summerwear'))
    name=models.CharField(max_length=50,verbose_name="Product Name")
    price=models.FloatField()
    pdetails=models.CharField(max_length=500, verbose_name="Product Details")
    cat=models.IntegerField(verbose_name="Category", choices=CAT)
    is_active=models.BooleanField(default=True,verbose_name="Available")
    pimage=models.ImageField(upload_to='image')

class Cart(models.Model):
    uid=models.ForeignKey(User, on_delete=models.CASCADE,db_column="user-id")
    pid=models.ForeignKey(Product, on_delete=models.CASCADE,db_column="prod-id")
    qty=models.IntegerField(default=1)

class Order(models.Model):
    order_id=models.CharField(max_length=50)
    uid=models.ForeignKey(User, on_delete=models.CASCADE,db_column="user-id")
    pid=models.ForeignKey(Product, on_delete=models.CASCADE,db_column="prod-id")
    qty=models.IntegerField(default=1)

class address(models.Model):
    uid = models.ForeignKey(User, on_delete=models.CASCADE, db_column="user-id")
    add = models.CharField(max_length=500, db_column="adrress")
    contact = models.CharField(max_length=20, default="") 
    pid = models.ForeignKey(Product, on_delete=models.CASCADE, db_column="prod-id", null=True, blank=True)
    qty = models.IntegerField(default=1)

# class Post(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     author = models.ForeignKey(User, on_delete=models.CASCADE)
#     updated_at = models.DateTimeField(auto_now=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title

# models.py
from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # You can add more fields here like bio, profile_pic etc.
    
    def __str__(self):
        return self.user.username

from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):  # or Post, Blog, etc.
    title = models.CharField(max_length=100)
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


    