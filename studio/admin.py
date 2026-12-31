from django.contrib import admin

from .models import Booking, Category, Package, Photo


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "place", "is_featured", "created_at"]
    list_filter = ["category", "is_featured"]


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ["name", "price", "duration", "photos_count"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["name", "package", "date", "status", "created_at"]
    list_filter = ["status"]

admin.site.site_header = 'Lipu Photography'
admin.site.site_title = 'Lipu Photography Admin'
admin.site.index_title = 'Booking Dashboard'
