from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'date_created',
        'is_published',
    )

    list_filter = (
        'is_published',
        'date_created',
    )

    search_fields = (
        'title',
        'content',
    )

    ordering = ('-date_created',)
