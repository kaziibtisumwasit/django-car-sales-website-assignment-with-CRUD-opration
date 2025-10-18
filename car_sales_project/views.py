from django.shortcuts import render,get_object_or_404
from brand.models import Brand
from car.models import Car
def home(request,brand_slug=None):
      brands = Brand.objects.all()
      cars = Car.objects.all()
      if brand_slug is not None:
            brand_slug = Brand.objects.get(slug=brand_slug) # brand slug = honda..Brand mdoel theke honda ke dhore anlam
            cars=Car.objects.filter(brand_name = brand_slug)
      return render(request,'home.html',{'brands' : brands,'cars' : cars})