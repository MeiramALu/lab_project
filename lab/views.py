from django.shortcuts import render

def home(request):
    return render(request, 'lab/home.html')

def projects(request):
    return render(request, 'lab/projects.html')

def news_list(request):
    return render(request, 'lab/news.html')

def laboratories(request):
    return render(request, 'lab/laboratories.html')