from django.shortcuts import render
from .models import Service

def portal_home(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'portal/home.html', {'services': services})
