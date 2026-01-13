# views.py
from django.shortcuts import render





from django.shortcuts import render
from .models import HeroBanner
from .models import CategoryBanner


def home(request):
    banners = HeroBanner.objects.filter(is_active=True)
    bannersed = CategoryBanner.objects.all()
    return render(request, 'home.html', {
        'banners': banners,
        'bannersed':bannersed
        })

def women(request):
    return render(request, 'women.html')

def men(request):
    return render(request, 'men.html')

def kids(request):
    return render(request, 'kids.html')

def brands(request):
    return render(request, 'brands.html')

def offers(request):
    return render(request, 'offers.html')
