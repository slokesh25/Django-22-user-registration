from django.shortcuts import render

# Create your views here.
from user_registration.models import *
from user_registration.forms import *

def registration(request):
    EUMFO=UserMF()
    EPMFO=ProfileMF()
    d={'EUMFO':EUMFO,'EPMFO':EPMFO}
    
    return render(request,'registration.html',d)
