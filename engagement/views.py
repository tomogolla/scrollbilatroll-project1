from django.shortcuts import render


def activity_view(request):
    return render(request, 'engagement.html')