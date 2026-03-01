from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from .models import AITool

class ToolListView(ListView):
    model = AITool
    template_name = 'ai_tools/tool_list.html'
    context_object_name = 'tools'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset

class ToolDetailView(DetailView):
    model = AITool
    template_name = 'ai_tools/tool_detail.html'
    context_object_name = 'tool'

class ToolCreateView(CreateView):
    model = AITool
    template_name = 'ai_tools/tool_form.html'
    fields = ['name', 'company', 'category', 'description', 'is_trending']
    success_url = reverse_lazy('ai_tools:tool_list')
