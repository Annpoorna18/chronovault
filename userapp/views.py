from django.shortcuts import render, redirect
from django.contrib import messages
from mainapp.models import *
from adminapp.models import *
from .models import *

# Payment
import stripe
from django.conf import settings
stripe.api_key = settings.STRIPE_SECRET_KEY


# ============================
# USER DASHBOARD
# ============================
def userdash(request):
    if 'userid' not in request.session:
        messages.error(request, "You are not logged in")
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    context = {
        'userid': userid,
        'user': user,
    }
    return render(request, "userdash.html", context)


# ============================
# USER LOGOUT
# ============================
def userlogout(request):
    if 'userid' in request.session:
        del request.session['userid']
        messages.success(request, "You are logged out")
    else:
        messages.warning(request, "Something went wrong")
    return redirect('index')


# ============================
# USER PROFILE
# ============================
def userprofile(request):
    if 'userid' not in request.session:
        messages.error(request, "You are not logged in")
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    return render(request, "userprofile.html", {'userid': userid, 'user': user})


# ============================
# EDIT PROFILE
# ============================
def editprofile(request):
    if 'userid' not in request.session:
        messages.error(request, "You are not logged in")
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    if request.method == "POST":
        user.name = request.POST.get('name')
        user.contactno = request.POST.get('contactno')
        user.address = request.POST.get('address')

        picture = request.FILES.get('profile')
        if picture:
            user.picture = picture

        user.save()
        messages.success(request, "Profile Updated")
        return redirect('userprofile')

    return render(request, "editprofile.html", {'userid': userid, 'user': user})


# ============================
# ADD TO CART
# ============================
def addtocart(request, wid):
    if 'userid' not in request.session:
        messages.error(request, "You are not logged in")
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    cart, created = Cart.objects.get_or_create(user=user)
    watch = Watch.objects.get(id=wid)

    if request.method == "POST":
        quantity = int(request.POST.get('quantity', 1))

        item, created = CartItem.objects.get_or_create(cart=cart, watch=watch)

        if not created:
            item.quantity += quantity
        else:
            item.quantity = quantity

        # STOCK CHECK
        if item.quantity > watch.stock:
            messages.error(request, "Quantity exceeds stock!")
            return redirect('watch_details', wid)

        item.save()
        messages.success(request, f"{watch.name} added to cart")
        return redirect('index')

    messages.error(request, "Something went wrong")
    return redirect('index')


# ============================
# VIEW CART
# ============================
def viewcart(request):
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    cart, created = Cart.objects.get_or_create(user=user)
    items = CartItem.objects.filter(cart=cart)

    total_price = sum(i.get_total_price() for i in items)

    return render(request, "viewcart.html", {
        'userid': userid,
        'user': user,
        'items': items,
        'total_price': total_price
    })


# ============================
# REMOVE ITEM
# ============================
def removeitem(request, id):
    if 'userid' not in request.session:
        return redirect('login')

    CartItem.objects.filter(id=id).delete()
    messages.success(request, "Item removed")
    return redirect('viewcart')


# ============================
# UPDATE ITEM QTY
# ============================
def updateitem(request, id, operator):
    if 'userid' not in request.session:
        return redirect('login')

    item = CartItem.objects.get(id=id)

    if operator == "+":
        item.quantity += 1
        if item.quantity > item.watch.stock:
            messages.warning(request, "Stock exceeded")
            return redirect('viewcart')

    elif operator == "-":
        item.quantity -= 1
        if item.quantity == 0:
            item.delete()
            return redirect('viewcart')

    item.save()
    return redirect('viewcart')


# ============================
# CHECKOUT
# ============================
def checkout(request):
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)
    cart = Cart.objects.get(user=user)
    items = CartItem.objects.filter(cart=cart)

    line_items = []

    for item in items:
        line_items.append({
            'price_data': {
                'currency': 'inr',
                'unit_amount': int(item.watch.price * 100),
                'product_data': {'name': item.watch.name},
            },
            'quantity': item.quantity,
        })

    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=line_items,
        mode='payment',
        success_url=request.build_absolute_uri('/userapp/payment-success/'),
        cancel_url=request.build_absolute_uri('/viewcart/'),
    )

    return redirect(session.url)


# ============================
# PAYMENT SUCCESS
# ============================
def payment_success(request):
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    cart = Cart.objects.get(user=user)
    items = CartItem.objects.filter(cart=cart)

    total = sum(i.get_total_price() for i in items)

    order = Order.objects.create(user=user, total_amount=total)

    for item in items:
        OrderItem.objects.create(
            order=order,
            watch=item.watch,
            quantity=item.quantity,
            price=item.watch.price
        )

        # Reduce stock
        item.watch.stock -= item.quantity
        item.watch.save()

    items.delete()

    return render(request, 'payment_success.html', {'order': order})


# ============================
# USER ORDERS
# ============================
def userorders(request):
    # Check if user is logged in
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    # Get all orders for this user
    orders = Order.objects.filter(user=user).order_by('-ordered_at')

    context = {
        'userid': userid,
        'user': user,
        'orders': orders
    }
    return render(request, "userorders.html", context)


# ============================
# ⭐ WISHLIST
# ============================
def addtowishlist(request, wid):
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)
    watch = Watch.objects.get(id=wid)

    wishlist, created = Wishlist.objects.get_or_create(user=user)

    WishlistItem.objects.get_or_create(
        wishlist=wishlist,
        watch=watch
    )

    messages.success(request, "Added to wishlist!")
    return redirect('watch_details', id=wid)



def wishlist(request):
    if 'userid' not in request.session:
        return redirect('login')

    userid = request.session.get('userid')
    user = UserInfo.objects.get(email=userid)

    wishlist, created = Wishlist.objects.get_or_create(user=user)
    items = WishlistItem.objects.filter(wishlist=wishlist)

    return render(request, "wishlist.html", {'items': items})



def removewishlist(request, id):
    WishlistItem.objects.filter(id=id).delete()
    messages.success(request, "Removed from wishlist")
    return redirect('wishlist')
