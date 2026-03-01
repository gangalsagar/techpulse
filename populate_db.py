import os
import django

# Set up Django environment manually
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TechPulse.settings')
django.setup()

from ai_tools.models import AITool
from tech_news.models import NewsArticle

def populate():
    print("Clearing existing entries...")
    AITool.objects.all().delete()

    print("Populating AI Tools...")
    gpt = AITool.objects.create(
        name="ChatGPT",
        company="OpenAI",
        category="Generative AI",
        description="A highly capable AI language model capable of generating human-like text, coding answers, and conversational dialogue over a wide variety of domains.",
        is_trending=True
    )

    copilot = AITool.objects.create(
        name="GitHub Copilot",
        company="Microsoft / GitHub",
        category="Coding Assistant",
        description="An AI pair programmer that provides autocomplete-style suggestions as you code, trained heavily on open-source repositories.",
        is_trending=True
    )

    midjourney = AITool.objects.create(
        name="Midjourney",
        company="Midjourney Inc.",
        category="Image Generation",
        description="An AI program that generates high-quality images from natural language descriptions, known for its artistic and highly stylized outputs.",
        is_trending=False
    )

    print("Populating Tech News...")
    NewsArticle.objects.create(
        title="OpenAI announces GPT-4o capabilities",
        content="OpenAI has released its newest model, GPT-4o, introducing reasoning capabilities across audio, vision, and text in real time with remarkably low latency.",
        ai_tool=gpt,
        url="https://openai.com/news/"
    )

    NewsArticle.objects.create(
        title="GitHub Copilot Enterprise launches",
        content="GitHub has expanded its Copilot offerings to include an Enterprise tier which can customize its knowledge base around a company's specific proprietary codebase.",
        ai_tool=copilot,
        url="https://github.com/blog"
    )

    NewsArticle.objects.create(
        title="Midjourney v6 Alpha Released",
        content="The highly anticipated V6 alpha introduces greatly improved prompt coherence, improved text generation within images, and striking photorealism.",
        ai_tool=midjourney,
        url="https://midjourney.com"
    )
    
    print("Done populating.")

if __name__ == '__main__':
    populate()
