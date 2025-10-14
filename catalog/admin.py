from django.contrib import admin
from .models import Author, Book, BookLoan


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name", "birth_date"]
    search_fields = ["name"]
    ordering = ["name"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "genre", "published_date"]
    list_filter = ["genre", "author"]
    search_fields = ["title", "author__name"]
    ordering = ("title",)


@admin.register(BookLoan)
class BookLoanAdmin(admin.ModelAdmin):
    list_display = ["user", "book", "borrowed_at", "returned_at", "is_returned"]
    list_filter = ["is_returned", "borrowed_at"]
    search_fields = ["user__email", "book__title"]
    ordering = ["-borrowed_at"]
