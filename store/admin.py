from django.contrib import admin
from .models import TV

@admin.register(TV)
class TVAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price', 'diagonal', 'in_stock')
    list_filter = ('brand', 'in_stock', 'resolution')
    search_fields = ('name', 'brand')
