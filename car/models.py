from django.db import models
from brand.models import Brand
from user.models import User
from django.core.validators import MinValueValidator
# Create your models here.
COLOUR_CHOICES = [
    ('Red' , 'RED'),
    ('Blue' , 'BLUE'),
    ('Green' , 'WHITE'),
    ('Black' , 'BLACK')
]
class Car(models.Model):
    model_no = models.CharField(max_length=100)
    brand_name = models.ForeignKey(Brand,on_delete=models.CASCADE,null=True,related_name='brand')
    colour = models.CharField(max_length=50,choices=COLOUR_CHOICES)
    description = models.TextField(null=True)
    price = models.FloatField(max_length=20)
    stock=models.PositiveIntegerField(null=True,blank=True)
    image = models.ImageField(upload_to='car/uploads/', blank=True, null=True, default='car/uploads/uwp4859077.png')
    
    
    def __str__(self):
        return f"{self.brand_name} - {self.model_no}"
    
    
## je model er shate one to many relation oi model er moddhe jar shate many relation 
##je model many hobe oi model e foreign key boshbe


class Comment(models.Model):
    car = models.ForeignKey(Car,on_delete=models.CASCADE,related_name='comment')
    name =models.CharField(max_length=100)
    email = models.EmailField()
    created_on = models.DateTimeField(auto_now_add=True)
    body = models.TextField()
    
    def __str__(self):
        return f"{self.name} -- {self.created_on}"
    
    
class Purchase(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='user_car_purchase')
    car = models.ForeignKey(Car,on_delete=models.CASCADE,related_name='car_purchase')
    purchase_date = models.DateField(auto_now_add=True)
    
    
    def __str__(self):
        return f"{self.user.username} -- {self.car.model_no} -- {self.car.brand_name}"