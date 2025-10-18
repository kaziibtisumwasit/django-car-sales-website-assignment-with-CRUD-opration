from django.shortcuts import render
from django.views.generic import CreateView
from .models import Brand
from .forms import addBrandForm
from django.urls import reverse_lazy
from django.contrib import messages
# Create your views here.



class addBrand(CreateView):
    model = Brand
    form_class = addBrandForm
    template_name='addbrand.html'
    success_url = reverse_lazy('home')
    
    def form_valid(self,form):
        messages.success(self.request,"Add New Brand Successfull!")
        return super().form_valid(form)
    def form_invalid(self,form):
        messages.error(self.request,"Somthings Are Wrong! Please Try Again ")
        return super().form_invalid(form)
    
    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = "Add New Brand"
        context['button'] = "Save Brand"
        return context