from django.db import models
from ai_tools.models import AITool

class NewsArticle(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
    url = models.URLField(max_length=500, blank=True)
    ai_tool = models.ForeignKey(AITool, on_delete=models.CASCADE, related_name='news_articles')

    def __str__(self):
        return self.title
