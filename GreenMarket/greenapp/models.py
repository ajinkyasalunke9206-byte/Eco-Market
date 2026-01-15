from django.db import models
from django.contrib.auth.models import User
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    mobile_number = models.CharField(max_length=15)
    address = models.TextField()
    branch = models.CharField(max_length=50)
    dob = models.DateField()
    gender = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.user.username}'s profile"

class Product(models.Model):
    product_img = models.ImageField(upload_to='productimage/')
    product_name = models.CharField(max_length=100) 
    product_price = models.IntegerField()
    product_stock = models.IntegerField()

    def __str__(self):
        return f"{self.product_name}"

class Cart(models.Model):
    product_img = models.ImageField(upload_to='productimage/')
    product_name = models.CharField(max_length=100)
    product_price = models.IntegerField()
    product_stock = models.IntegerField()

    def __str__(self):
        return f"{self.product_name}"
    
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    order_id = models.CharField(max_length=50)
    amount = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.order_id