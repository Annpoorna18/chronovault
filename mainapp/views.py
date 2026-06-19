from django.shortcuts import render, redirect 
from .models import *
from django.contrib import messages
from adminapp.models import *
# Create your views here.
def index(request):
    watches = Watch.objects.all()   # FIXED: you forgot .all()

    userid = request.session.get('userid')

    context = {
        'watches': watches,       # ADD this so you can show watches in template
        'userid': userid
    }
    return render(request, "index.html", context)


def about(request):
    return render(request, "about.html")    

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            user = LoginInfo.objects.get(usertype="user",username=username,password=password)
            if user is not None:
                messages.success(request,"Welcome User")
                request.session['userid']=user.username
                return redirect('index')
        except LoginInfo.DoesNotExist:
                messages.error(request, "Invalid Credentials")
                return redirect('login')
    return render(request, "login.html")   

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contactno = request.POST.get('contactno')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        Enquiry.objects.create(name=name,email=email,contactno=contactno,subject=subject,message=message)
        messages.success(request, "Enquiry has been submitted successfully.")
        return redirect('contact')
    return render(request, "contact.html")    

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contactno = request.POST.get('contactno')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')
        if password !=cpassword:
            messages.warning(request,"password and confirm passsword do not matched.")
            return redirect('register')
        check = LoginInfo.objects.filter(username=email)
        if check:
            messages.warning(request,"This email is alredy registered.")
            return redirect('register')
        log = LoginInfo(username = email, password=password)
        user = UserInfo(login=log, name=name, email=email, contactno=contactno)
        log.save()
        user.save()
        messages.success(request,"Registration Successfull")
        return redirect('register')
    return render(request, "register.html")     

def adminlogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            admin = LoginInfo.objects.get(usertype="admin",username=username,password=password)
            if admin is not None:
                messages.success(request,"Welcome Admin")
                request.session['adminid']=admin.username
                return redirect('admindash')
        except LoginInfo.DoesNotExist:
                messages.error(request, "Invalid Credentials")
                return redirect('adminlogin')
    return render(request, "adminlogin.html")

def watch_details(request,id):
    watch = Watch.objects.get(id=id)
    context = {
        'watch' : watch
    }
    return render(request, "watch_details.html",context)



def category(request):
    men_watches = Watch.objects.filter(category__name__iexact='Men')
    women_watches = Watch.objects.filter(category__name__iexact='Women')
    kids_watches = Watch.objects.filter(category__name__iexact='Kids')
    smart_watches = Watch.objects.filter(category__name__iexact='Smartwatch ')

    context = {
        'men': men_watches,
        'women': women_watches,
        'kids': kids_watches,
        'smart': smart_watches,
    }
    return render(request, 'category.html', context)



from django.db.models import Q

def search(request):
    query = request.GET.get("q", "").strip()

    watches = Watch.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(brand__icontains=query) |
        Q(category__name__icontains=query)

    )

    categories = Category.objects.filter(
        Q(name__icontains=query)
    )

    context = {
        "query": query,
        "watches": watches,
        "categories": categories
    }
    return render(request, "search.html", context)

from django.shortcuts import redirect
from django.contrib import messages
from .models import Subscription

def subscribe(request):
    if request.method == "POST":
        email = request.POST.get('email')  # must match input name

        if email:
            if Subscription.objects.filter(email=email).exists():
                messages.warning(request, "You are already subscribed!")
            else:
                Subscription.objects.create(email=email)
                messages.success(request, "Thank you for subscribing!")
        else:
            messages.error(request, "Please enter a valid email!")

    return redirect('index')  # redirect to homepage
