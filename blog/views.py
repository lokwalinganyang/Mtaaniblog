from django.shortcuts import render, get_object_or_404, redirect # Added redirect
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Post, Category
from .models import Newsletter  # Imported Newsletter model
from .models import Comment  # Imported Comment model
from .forms import CommentForm
import django.contrib.messages as messages


def index(request):
    query = request.GET.get('q')
    if query:
        posts_list = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).distinct().order_by('-created_at')
    else:
        posts_list = Post.objects.all().order_by('-created_at')

    featured_posts = Post.objects.filter(is_featured=True).order_by('-created_at')[:3]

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

# THE FIXED SINGLE POST_DETAIL FUNCTION
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(active=True).order_by('created_on')
    related_posts = Post.objects.filter(category=post.category).exclude(id=post.id).order_by('?')[:3]
    categories = Category.objects.all()
    latest_news = Post.objects.all().order_by('-created_at')[:5]

    # Handle Comment Submission
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            messages.success(request, 'Your comment has been submitted and is awaiting approval.')
            return redirect('post_detail', slug=post.slug)
    else:
        comment_form = CommentForm()
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'related_posts': related_posts,
        'categories': categories,
        'posts': latest_news, 
        'comments': comments,      
        'comment_form': comment_form 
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
def newsletter_subscribe(request):
    if request.method == "POST":
        email = request.POST.get('email')
        if email:
            # This logic ensures it saves
            obj, created = Newsletter.objects.get_or_create(email=email)
            if created:
                messages.success(request, "Success!")
            else:
                messages.info(request, "Already subscribed!")
    return redirect(request.META.get('HTTP_REFERER', 'index'))