from django import forms
from user_registration.models import *

class UserMF(forms.ModelForm):
    class Meta:
        model= User
        fields= ['username','password','email']
        help_texts={'username':''}

class ProfileMF(forms.ModelForm):
    class Meta:
        model= Profile
        fields= ['profile','address']
        
