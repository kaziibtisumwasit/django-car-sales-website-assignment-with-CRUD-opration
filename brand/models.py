from django.db import models

# Create your models here.

# BRAND_CHOICE = (
#     ('BMW' , 'BMW'),
#     ('TVS' , 'TVS')
# )

class Brand(models.Model):
    brand_name = models.CharField(max_length=50,unique=True)
    slug = models.SlugField(max_length=100,unique=True,null=True,blank=True)
    
    
    def __str__(self):
        return self.brand_name