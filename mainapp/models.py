from django.db import models

# Create your models here.
class Enquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    contactno = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    enqdate = models.DateTimeField(auto_now_add=True)
    


class LoginInfo(models.Model):
    usertype = models.CharField(max_length=15,default='user')
    username = models.CharField(max_length=200,unique=True)
    password = models.CharField(max_length=256)
    def __str__(self):
        return f"{self.username} - {self.usertype}"

class UserInfo(models.Model):
    login = models.OneToOneField(LoginInfo, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    contactno = models.CharField(max_length=15)
    address = models.TextField()
    picture = models.ImageField(upload_to='user_profiles')

from django.db import models

class Subscription(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

    
