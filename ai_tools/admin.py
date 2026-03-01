from django.contrib import admin
from .models import AITool

@admin.register(AITool)
class AIToolAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'category', 'is_trending')
    search_fields = ('name', 'company', 'category')
    list_filter = ('category', 'is_trending')
