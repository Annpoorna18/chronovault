from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum

from mainapp.models import Enquiry, LoginInfo
from .models import Category, Watch


# ================= ADMIN DASHBOARD =================
def admindash(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    total_categories = Category.objects.count()
    total_watches = Watch.objects.count()

    # Total stock
    total_stock = Watch.objects.aggregate(total=Sum('stock'))['total'] or 0

    # Unique brands
    total_brands = Watch.objects.values('brand').distinct().count()

    context = {
        'total_categories': total_categories,
        'total_watches': total_watches,
        'total_stock': total_stock,
        'total_brands': total_brands,
    }

    return render(request, 'admindash.html', context)


# ================= ADMIN LOGOUT =================
def adminlogout(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(request, 'You are logged out.')
    else:
        messages.error(request, 'Something went wrong.')

    return redirect('index')


# ================= ADD CATEGORY =================
def addcat(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    adminid = request.session.get('adminid')

    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')

        if Category.objects.filter(name=name).exists():
            messages.warning(request, "Category already exists.")
            return redirect('addcat')

        Category.objects.create(
            name=name,
            description=description
        )

        messages.success(request, "Category added successfully.")
        return redirect('addcat')

    context = {'adminid': adminid}
    return render(request, "addcat.html", context)


# ================= VIEW CATEGORY =================
def viewcat(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    categories = Category.objects.all()

    context = {
        'adminid': request.session.get('adminid'),
        'category': categories
    }

    return render(request, "viewcat.html", context)


# ================= ADD WATCH =================
def addwatch(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    categories = Category.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        catid = request.POST.get('catid')
        description = request.POST.get('description')
        original_price = request.POST.get('original_price')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        image = request.FILES.get('image')

        category = Category.objects.get(id=catid)

        Watch.objects.create(
            name=name,
            brand=brand,
            category=category,
            description=description,
            original_price=original_price,
            price=price,
            image=image,
            stock=stock
        )

        messages.success(request, "Watch added successfully.")
        return redirect('addwatch')

    context = {
        'adminid': request.session.get('adminid'),
        'categories': categories
    }

    return render(request, "addwatch.html", context)


# ================= VIEW WATCH =================
def viewwatch(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    watches = Watch.objects.all().order_by('-created_at')

    context = {
        'adminid': request.session.get('adminid'),
        'watch': watches
    }

    return render(request, "viewwatch.html", context)


# ================= EDIT WATCH =================
def editwatch(request, id):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    watch = get_object_or_404(Watch, id=id)
    categories = Category.objects.all()

    if request.method == "POST":
        watch.name = request.POST.get('name')
        watch.brand = request.POST.get('brand')
        watch.category = Category.objects.get(id=request.POST.get('catid'))
        watch.description = request.POST.get('description')
        watch.original_price = request.POST.get('original_price')
        watch.price = request.POST.get('price')
        watch.stock = request.POST.get('stock')

        if request.FILES.get('image'):
            watch.image = request.FILES.get('image')

        watch.save()

        messages.success(request, "Watch updated successfully.")
        return redirect('viewwatch')

    context = {
        'adminid': request.session.get('adminid'),
        'watch': watch,
        'categories': categories
    }

    return render(request, "editwatch.html", context)


# ================= DELETE WATCH =================
def deletewatch(request, id):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    watch = get_object_or_404(Watch, id=id)
    watch.delete()

    messages.success(request, "Watch deleted successfully.")
    return redirect('viewwatch')


# ================= EDIT CATEGORY =================
def editcat(request, id):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    category = get_object_or_404(Category, id=id)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.description = request.POST.get("description")
        category.save()

        messages.success(request, "Category updated successfully.")
        return redirect("viewcat")

    context = {
        "category": category
    }

    return render(request, "editcat.html", context)


# ================= DELETE CATEGORY =================
def deletecat(request, id):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    category = get_object_or_404(Category, id=id)
    category.delete()

    messages.success(request, "Category deleted successfully.")
    return redirect('viewcat')


# ================= VIEW ENQUIRIES =================
def viewenqs(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    enqs = Enquiry.objects.all()

    context = {
        'adminid': request.session.get('adminid'),
        'enqs': enqs,
    }

    return render(request, "viewenqs.html", context)


# ================= CHANGE PASSWORD =================
def changepassword(request):
    if 'adminid' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('adminlogin')

    admin_username = request.session.get('adminid')

    admin = LoginInfo.objects.get(
        username=admin_username,
        usertype='admin'
    )

    if request.method == "POST":
        oldpassword = request.POST.get('oldpassword')
        newpassword = request.POST.get('newpassword')
        confirmpassword = request.POST.get('confirmpassword')

        if admin.password != oldpassword:
            messages.error(request, "Current password is incorrect.")
            return redirect('changepassword')

        if newpassword != confirmpassword:
            messages.error(request, "Passwords do not match.")
            return redirect('changepassword')

        if oldpassword == newpassword:
            messages.warning(request, "New password cannot be same as old password.")
            return redirect('changepassword')

        admin.password = newpassword
        admin.save()

        messages.success(request, "Password updated successfully.")
        return redirect('admindash')

    return render(request, "changepassword.html")