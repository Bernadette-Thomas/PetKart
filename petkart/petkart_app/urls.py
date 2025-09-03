
from django.urls import path
from . import views
from .views import User_register

#written . (dot) in above line bcz from ecom_app import views

from petkart_app.views import SimpleView
from django.conf.urls.static import static
from petkart import settings

urlpatterns = [
    path('about', views.about),
    path('contact',views.contact),
    path('edit/<recid>',views.edit),  #edit/5
    path('add/<x>/<y>',views.addition),
    path('myview', SimpleView.as_view()),
    path('hello', views.hello),
    path('', views.home),
    #path('pdetails',views.product_details),
    path('register',views.register),
    path('login',views.user_login),
    path('logout',views.user_logout),
    path('catfilter/<cv>',views.catfilter),
    path('sort/<sv>',views.sort),
    path('range',views.range),
    path('pdetails/<pid>',views.product_details),
    path('addtocart/<pid>',views.addtocart),
    path('viewcart',views.viewcart),
    path('remove/<cid>',views.remove),
    path('removeprod/<cid>',views.removeprod),
    path('updateqty/<qv>/<cid>',views.updateqty),
    path('placeorder',views.placeorder),
    path('makepayment',views.makepayment),
    path('sendmail',views.sendusermail),


]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# FOR DEBUG=False ONLY IN LOCAL DEV (not for production)
if not settings.DEBUG:
    from django.views.static import serve
    from django.urls import re_path

    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
        re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATICFILES_DIRS[0]}),
    ]