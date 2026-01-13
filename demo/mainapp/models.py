from django.db import models


class SiteLogo(models.Model):
    logo = models.ImageField(upload_to='logos/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Site Logo"


from django.db import models

class HeroBanner(models.Model):
    POSITION_CHOICES = [
        ('left', 'Left'),
        ('right', 'Right'),
    ]

    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)
    image = models.ImageField(upload_to='banners/')
    button_text = models.CharField(max_length=50, default="Shop Now")
    button_position = models.CharField(
        max_length=10,
        choices=POSITION_CHOICES,
        default='left'
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


from django.db import models

class CategoryBanner(models.Model):
    CATEGORY_CHOICES = [
        ('men', 'Mens'),
        ('women', 'Womens'),
        ('kids', 'Kids'),
    ]

    title = models.CharField(max_length=50)
    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES,
        unique=True
    )
    image = models.ImageField(upload_to='categories/')
    url_name = models.CharField(
        max_length=50,
        help_text="URL name from urls.py (men, women, kids)"
    )

    def __str__(self):
        return self.title
