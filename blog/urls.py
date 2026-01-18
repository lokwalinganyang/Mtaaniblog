from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('category/<int:category_id>/', views.category_posts, name='category_posts'), 
    path('about/', views.about, name='about'),
    path('privacy/', views.privacy, name='privacy'),
    path('subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
]