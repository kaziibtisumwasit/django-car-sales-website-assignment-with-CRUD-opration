from django.shortcuts import render,redirect
from .forms import createUserForm
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout,login
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import userUpdateForm
from django.contrib.auth.decorators import login_required
# Create your views here.

# class userRegister(CreateView):
#       form_class = createUserForm
#       template_name = 'adduser.html'
#       success_url = reverse_lazy('home')
#       # extra_context = {"type" : "Create New Account"}
#       def get_context_data(self, **kwargs):
#             context=super().get_context_data(**kwargs)
#             context['type'] = 'Create New User'
#             context['button'] = 'Sign Up'
#             return context

def userRegister(request):
      if request.method== 'POST':
            form = createUserForm(request.POST)
            if form.is_valid():
                  new_user=form.save() # je user ta ekhon create holo oi object ta ekta variable e nilam
                  login(request,new_user) # ei user ta ke account khular por automatically login korai dilam 
                  messages.success(request,"Your Account Creation Successfull")
                  return redirect('home')
            else:
                  messages.error(request,"Sonthings Is Wrong")
                  return redirect('register')
      else:
            form = createUserForm()
      return render(request,'adduser.html',{'form' : form , 'type' : "Create User Account" , 'button' : 'Signup'})
      
      
      
class UserLogin(LoginView):
      template_name = 'adduser.html'
      form_class = AuthenticationForm #This is jango built in form where user name & password fields available
      
      
      def get_success_url(self): 
            return reverse_lazy('home')
      def form_valid(self, form):
          messages.success(self.request,"Logged In Successfully ")
          return super().form_valid(form)
      
      def form_invalid(self,form):
            messages.warning(self.request,"Your Login information is not correct!")
            return super().form_invalid(form)
      def get_context_data(self,**kwargs):
            context = super().get_context_data(**kwargs)
            context['type'] = 'User Login'
            context['button'] = 'Login'
            return context
@login_required
def userLogout(request):
      logout(request)
      return redirect('home')

@login_required
def userProfile(request):
      purchase = request.user.user_car_purchase.all() ## ei user ta joto gula car kinse sob niye aslam
      # for i in purchase:
      #       print(i.car.model_no)
      #       print(i.car.brand_name)
      #       print(i.car.colour)
      #       print("_________________")
      return render(request,'profile.html',{'data':request.user,'purchase':purchase})


@login_required
def editProfile(request):
      if request.method == 'POST':
            form = userUpdateForm(request.POST,instance=request.user) #request.user ==> ei login kora user er je datagula data base e save ache ta ene ei form e boshai dewa
            if form.is_valid():
                  form.save()
                  # username = form.cleaned_data('username')
                  messages.success(request,"Your Profile Edit Successfull")
                  return redirect('profile')
            else:
                  messages.info(request,"Somethings wrong Please Try Again")
                  
      else:
            form = userUpdateForm(instance=request.user)
      return render(request,'editprofile.html',{'form' : form , 'type' : 'User Profile Update' ,'button' : "Done"})
      
            
