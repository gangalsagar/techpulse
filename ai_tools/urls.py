from django.urls import path
from .views import ToolListView, ToolDetailView, ToolCreateView

app_name = 'ai_tools'

urlpatterns = [
    path('', ToolListView.as_view(), name='tool_list'),
    path('<int:pk>/', ToolDetailView.as_view(), name='tool_detail'),
    path('add/', ToolCreateView.as_view(), name='tool_add'),
]
