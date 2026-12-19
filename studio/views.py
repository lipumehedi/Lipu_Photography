from django.shortcuts import redirect, render

from .forms import BookingForm
from .models import Category, Package, Photo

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

def packages(request):
    packages = Package.objects.all().order_by('price')
    return render(request, 'studio/packages.html', {'packages': packages})


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('studio:booking_done')
    else:
        form = BookingForm()
    return render(request, 'studio/booking.html', {'form': form})


def booking_done(request):
    return render(request, 'studio/booking_done.html')


def about(request):
    return render(request, 'studio/about.html')