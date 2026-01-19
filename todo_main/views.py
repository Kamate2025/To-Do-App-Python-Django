# from django.http import HttpResponse
from django.shortcuts import render

from todos.models import Task

def home(request):
    task = Task.objects.filter(is_completed=False)
    context = {
        'task': task
    }
    
    return render(request, 'home.html', context)
