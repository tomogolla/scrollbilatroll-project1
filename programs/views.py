from django.shortcuts import render

def programs_view(request):
    return render(request, 'programs.html')