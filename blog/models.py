from django.db import models
import math

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, help_text="Unique identifier for the post URL")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    headline_image = models.ImageField(upload_to='news/')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False, help_text="Check this to show post in the top carousel")

    def __str__(self):
        return self.title

    @property
    def reading_time(self):
        words_per_minute = 200
        words = len(self.content.split())
        minutes = math.ceil(words / words_per_minute)
        return f"{minutes} min read"

class Advert(models.Model):
    LOCATION_CHOICES = [
        ('top', 'Top Banner (728x90)'),
        ('sidebar', 'Sidebar Square (300x250)'),
        ('mid_post', 'Mid-Post Banner'),
    ]
    
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='ads/')
    link = models.URLField(help_text="Where the ad should lead")
    location = models.CharField(max_length=20, choices=LOCATION_CHOICES, unique=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} ({self.get_location_display()})"

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=80)
    email = models.EmailField()
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=False) 

    class Meta:
        ordering = ['-created_on']

    def __str__(self):
        return f'Comment by {self.name} on {self.post}'

# MOVE THIS TO THE LEFT MARGIN (No spaces before 'class')
class Newsletter(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email