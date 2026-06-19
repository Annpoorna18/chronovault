from django.urls import path
from . import views

urlpatterns = [
    path('admindash/',views.admindash, name='admindash'),
    path('adminlogout/',views.adminlogout, name='adminlogout'),
    path('addcat/',views.addcat, name='addcat'),
    path('viewcat/',views.viewcat, name='viewcat'),
    path('viewenqs/',views.viewenqs, name='viewenqs'),
    path('addwatch/',views.addwatch, name='addwatch'),
    path('viewwatch/',views.viewwatch, name='viewwatch'),
    path('editwatch/<id>,',views.editwatch, name='editwatch'),
    path('deletewatch/<id>,',views.deletewatch, name='deletewatch'),
    path('editcat/<id>,',views.editcat, name='editcat'),
    path('deletecat/<id>,',views.deletecat, name='deletecat'),
    path('changepassword/',views.changepassword, name='changepassword'),
]