# from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    # return HttpResponse("Hello World!")
    return render(request, 'home.html')

def about(request):
    # return HttpResponse("About this company")
    return render(request, 'about.html')

def player(request):
    return render(request, 'player.html')