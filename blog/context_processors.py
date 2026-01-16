from .models import Category, Advert

def category_renderer(request):
    return {
        'categories': Category.objects.all(), # Added the missing comma here
        'ad_top': Advert.objects.filter(location='top', is_active=True).first(),
        'ad_sidebar': Advert.objects.filter(location='sidebar', is_active=True).first(),
        'ad_mid': Advert.objects.filter(location='mid_post', is_active=True).first(),
    }