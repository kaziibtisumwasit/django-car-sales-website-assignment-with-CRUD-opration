from django.urls import path
from . import views

urlpatterns = [
    path('add_brand/',views.addBrand.as_view(),name='addbrand'),
]
