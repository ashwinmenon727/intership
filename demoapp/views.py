from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("Welcome to the Internship App Home Page!")
def about(request):
    return HttpResponse("This is the page about the instershipp app." \
    "In here u can find more information about the intership" \
    "")
def page2(request):
    return render(request, 'myfile.html')
def login(request):
    return render(request, 'login.html')