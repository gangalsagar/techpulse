from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tools/', include('ai_tools.urls')),
    path('news/', include('tech_news.urls')),
    path('', RedirectView.as_view(url='/tools/', permanent=False)),
]
