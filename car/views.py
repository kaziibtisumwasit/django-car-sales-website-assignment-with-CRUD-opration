from django.shortcuts import render,get_object_or_404,redirect
from django.views.generic import CreateView,UpdateView,DeleteView,DetailView
from .models import Car,Comment,Purchase
from .forms import addCarForms,CommentForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.


class addCar(CreateView):
    model = Car
    form_class = addCarForms
    template_name = 'addcar.html'
    success_url = reverse_lazy('home')
    
    def form_valid(self,form):
        messages.success(self.request,"Add Car Successfull")
        return super().form_valid(form)
    def form_invalid(self,form):
        messages.error(self.request,"Somthings Are Wrong! Please Try Again")
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] ="Add A New Car"
        context['button'] = "Add Car"
        return context
        


class editCar(UpdateView):
    model = Car
    form_class = addCarForms
    template_name = 'addcar.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')
    
    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = "Edit Car"
        context['button'] = "Done"
        return context


class CarDelete(DeleteView):
    model = Car
    template_name = 'delete.html'
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'id'
    
    
    
def carDetail(request,id):
    selected_car =Car.objects.get(pk=id)
    comments = selected_car.comment.all() # specific car er moddhe theke comment model e gelam oi car er sob comment anlam
    if request.method == 'POST':
        form = CommentForm(data= request.POST)
        if form.is_valid():
            new_comment=form.save(commit=False) # form ta data base e save korlam na & form er data ta new comment variable e nilam
            new_comment.car = selected_car # newComment er model theke car er value set korlam selected car take
            new_comment.name=request.user
            new_comment.email=request.user.email
            new_comment.save() # new comment ta database e save korlam
            messages.success(request,"Your Comment Successfull")
            return redirect('detail',id)
    else:
        form = CommentForm()
    return render(request,'carview.html',{'car' : selected_car,'form' : form,'comments' : comments}) 


# class carDetail(DetailView):
#     model = Car
#     pk_url_kwargs = 'id'
#     template_name = 'carview.html'
    
    
#     def get_context_data(self,*args,**kwargs):
#         context=super().get_context_data(*args,**kwargs)
#         context['car']=self.object






# def buy_car(request,id):
#     selected_car = Car.objects.get(pk=id) # ID diye buy now te click kora specific car ta ke dhorlam
#     if selected_car.stock is not None and selected_car.stock > 0:
#         Purchase.objects.create(user=request.user, car=selected_car)
#         selected_car.stock -= 1
#         selected_car.save()
#         messages.success(request,"Car Buy successfull!")
#     else:
#         messages.error(request,"You Are Already Purchase This Car! ")
#     return redirect('profile')

def buy_car(request,id):
    selected_car = Car.objects.get(pk = id) # je car ta select korsi oi car er buy now button e click er por specific car er object ta ke dhorlam
    if selected_car.stock is not None and selected_car.stock>0:
        Purchase.objects.create(user=request.user,car = selected_car) # purchase model er ekta object create korlam
        selected_car.stock -= 1 # buy now te click kora te ekta stock - korlam
        selected_car.save() ## ekta car stock theke komalam ota selected_car model e r data base e save korlam
        messages.success(request,"Congratulations !Your Are Buy A new Car! ")
        return redirect('profile')
    else :
        messages.error("Not purchasing This time ")
        return redirect('detail', id)