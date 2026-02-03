from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import NewsArticle, NewsCategory

def news_list(request):
    """List all published news articles"""
    articles = NewsArticle.objects.filter(is_published=True)
    featured = articles.filter(featured=True)[:3]
    
    # Pagination
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    articles = paginator.get_page(page_number)
    
    context = {
        'articles': articles,
        'featured': featured,
    }
    return render(request, 'news/list.html', context)

def article_detail(request, slug):
    """Article detail view"""
    article = get_object_or_404(NewsArticle, slug=slug, is_published=True)
    
    # Increment view count
    article.view_count += 1
    article.save(update_fields=['view_count'])
    
    # Get related articles
    related = NewsArticle.objects.filter(
        category=article.category,
        is_published=True
    ).exclude(id=article.id)[:3]
    
    # Get approved comments
    comments = article.comments.filter(is_approved=True)
    
    context = {
        'article': article,
        'related': related,
        'comments': comments,
    }
    return render(request, 'news/detail.html', context)

def category_articles(request, slug):
    """Articles by category"""
    category = get_object_or_404(NewsCategory, slug=slug)
    articles = NewsArticle.objects.filter(
        category=category,
        is_published=True
    )
    
    # Pagination
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    articles = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'articles': articles,
    }
    return render(request, 'news/category.html', context)
