from django.shortcuts import render


def tried(request):
    return render(request, 'tried.html')