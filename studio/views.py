from django.shortcuts import render

from .models import Category, Photo


def home(request):
    featured_photos = Photo.objects.filter(is_featured=True)[:6]
    categories = Category.objects.all()
    return render(request, 'studio/home.html', {
        'featured_photos': featured_photos,
        'categories': categories,
    })


def gallery(request):
    category_id = request.GET.get('category')
    photos = Photo.objects.all().order_by('-created_at')
    if category_id:
        photos = photos.filter(category_id=category_id)
    categories = Category.objects.all()
    return render(request, 'studio/gallery.html', {
        'photos': photos,
        'categories': categories,
        'selected_category': category_id,
    })