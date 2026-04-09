from django.contrib import admin
from .models import Brand, Car


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'country', 'founded_year', 'is_active', 'created_at']
    search_fields = ['name', 'country']
    list_filter = ['is_active', 'country']


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['id', 'brand', 'model_name', 'year', 'price', 'fuel_type', 'is_available', 'created_at']
    search_fields = ['model_name', 'brand__name', 'color']
    list_filter = ['fuel_type', 'transmission', 'is_available', 'brand']