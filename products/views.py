from django.test import TestCase
from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

# Create your tests here.

def index(request):
    products = Product.objects.all()
    return render(request, "index.html", {"products": products})


def new(request):
    return HttpResponse("New Products")