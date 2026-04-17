from django.shortcuts import render
from .models import Params

# Create your views here.

def index(request):
    params = Params.objects.first()
    return render(request,'index.html', {'params': params})