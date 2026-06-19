from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('category/',views.category,name='category'),
    path('contact/',views.contact,name='contact'),
    path('login/',views.login,name='login'),
    path('register/',views.register,name='register'),
    path('adminlogin/',views.adminlogin,name='adminlogin'),
   
    path('search/',views.search,name='search'),
    path('watch/<int:id>/', views.watch_details, name='watch_details'),
    path('subscribe/', views.subscribe, name='subscribe'),

]