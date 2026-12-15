from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author__name', 'price')
    list_filter = ('is_available',)
    search_fields = ('title', 'author__name')
