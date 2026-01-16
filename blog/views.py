from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Post, Category

def index(request):
    query = request.GET.get('q')
    
    # 1. Main Feed Logic
    if query:
        posts_list = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).distinct().order_by('-created_at')
    else:
        posts_list = Post.objects.all().order_by('-created_at')

    # 2. Updated Carousel Logic
    # This pulls only the posts you've checked as "is_featured" in the Admin
    featured_posts = Post.objects.filter(is_featured=True).order_by('-created_at')[:3]

    # 3. Pagination
    paginator = Paginator(posts_list, 10)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    return render(request, 'blog/index.html', {
        'featured_posts': featured_posts,
        'posts': posts,
        'categories': categories,
        'search_query': query
    })

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    related_posts = Post.objects.filter(category=post.category).exclude(id=post.id).order_by('?')[:3]
    categories = Category.objects.all()
    
    # ADDED THIS LINE: Fetch the 5 latest news items for the ticker
    latest_news = Post.objects.all().order_by('-created_at')[:5]
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'related_posts': related_posts,
        'categories': categories,
        'posts': latest_news, # This makes the ticker work on this page
    })

def category_posts(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    posts_list = Post.objects.filter(category=category).order_by('-created_at')
    
    paginator = Paginator(posts_list, 10)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    return render(request, 'blog/index.html', {
        'category': category,
        'posts': posts,
        'categories': categories
    })

def about(request):
    return render(request, 'blog/about.html')

def privacy(request):
    return render(request, 'blog/privacy.html')