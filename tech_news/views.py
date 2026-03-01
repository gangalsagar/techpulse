from django.shortcuts import render, get_object_or_404
from .models import NewsArticle

def news_list(request):
    query = request.GET.get('q')
    articles = NewsArticle.objects.all().order_by('-published_date')
    if query:
        articles = articles.filter(title__icontains=query)
    
    context = {
        'articles': articles,
        'query': query
    }
    return render(request, 'tech_news/news_list.html', context)

def news_detail(request, pk):
    article = get_object_or_404(NewsArticle, pk=pk)
    return render(request, 'tech_news/news_detail.html', {'article': article})
