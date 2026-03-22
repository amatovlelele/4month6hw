from django.contrib import admin
from .models import Settings

# Register your models here.
@admin.register(Settings)
class SettingsAdmin(admin.ModelAdmin):
    list_display = ('title', 'phone', 'email', 'address', 'working_hours')
    search_fields = ('title', 'phone', 'email', 'address', 'working_hours')
    list_filter = ('created_at', 'updated_at')