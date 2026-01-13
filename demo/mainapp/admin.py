from django.contrib import admin
from .models import SiteLogo

admin.site.register(SiteLogo)


from django.contrib import admin
from .models import HeroBanner

@admin.register(HeroBanner)
class HeroBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'button_position', 'is_active')
    list_filter = ('button_position', 'is_active')


from django.contrib import admin
from .models import CategoryBanner

@admin.register(CategoryBanner)
class CategoryBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'category')
