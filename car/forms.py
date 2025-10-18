from django import forms
from .models import Car,Comment

class addCarForms(forms.ModelForm):
    model_no= forms.CharField(required=True,label='Car Model Number')
    price = forms.FloatField(required=True)
    class Meta:
        model = Car
        fields = '__all__'
        
        
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields =['body']