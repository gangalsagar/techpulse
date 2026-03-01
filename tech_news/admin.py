from django.contrib import admin
from .models import NewsArticle

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'ai_tool', 'published_date')
    search_fields = ('title', 'content')
    list_filter = ('ai_tool',)
