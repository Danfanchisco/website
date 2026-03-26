from django.shortcuts import render
from django.template import loader

from django.http import HttpResponse
# Create your views here.


def index(request):
    return HttpResponse("Hello world!")

def home(request):
  template = loader.get_template('index.html')
  return HttpResponse(template.render())

def about(request):
  template = loader.get_template('home.html')
  return HttpResponse(template.render())