from django.contrib import admin

# Register your models here.
from .models import Catogory, Job
@admin.register(Catogory)
class CatogoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'company_name', 'created_at']
    search_fields = ['title', 'company_name']
    list_filter = ['created_at']    
    
    