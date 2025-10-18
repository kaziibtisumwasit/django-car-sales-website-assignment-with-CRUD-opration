from django import forms 
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
class createUserForm(UserCreationForm):
      email = forms.EmailField(required=True)
      date_joined = forms.DateField(label='Created Account',initial=timezone.now,widget=forms.DateInput(attrs={'type': 'date', # which type of field
                                                                                                               'disable': True , # disable editing or input
                                                                                                               'readonly':True})) # user  on;y see this field but can't input date
      class Meta:
            model = User
            fields = ['first_name','last_name','username','email','date_joined']
            
            
# class userLoginForm(forms.ModelForm):
#       # email = forms.EmailField(required=True)
#       class Meta:
#             model = User
#             fields = ['username','password']

class userUpdateForm(forms.ModelForm):
      class Meta:
            model = User
            fields = ['first_name','last_name','username','email']