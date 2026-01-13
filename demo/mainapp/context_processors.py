# context_processors.py
from .models import SiteLogo

def site_logo(request):
    return {
        'logo': SiteLogo.objects.last()
    }
