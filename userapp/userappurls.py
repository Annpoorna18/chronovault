from django.urls import path
from . import views

urlpatterns = [
    path('userdash/', views.userdash, name='userdash'),
    path('userlogout/', views.userlogout, name='userlogout'),
    path('editprofile/', views.editprofile, name='editprofile'),
    path('userprofile/', views.userprofile, name='userprofile'),

    # CART
    path('viewcart/', views.viewcart, name='viewcart'),
    path('addtocart/<int:wid>/', views.addtocart, name='addtocart'),
    path('removeitem/<int:id>/', views.removeitem, name='removeitem'),
    path('updateitem/<int:id>/<str:operator>/', views.updateitem, name='updateitem'),

    # PAYMENT
    path('checkout/', views.checkout, name='checkout'),
    path('payment-success/', views.payment_success, name='payment_success'),

    # ORDERS
    path('userorders/', views.userorders, name='userorders'),

    # WISHLIST
    path('wishlist/', views.wishlist, name='wishlist'),
    path('addtowishlist/<int:wid>/', views.addtowishlist, name='addtowishlist'),
    path('removewishlist/<int:id>/', views.removewishlist, name='removewishlist'),
]
