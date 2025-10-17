from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Author, Book, BookLoan


User = get_user_model()


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ["id", "name", "birth_date"]


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source="author.name")

    class Meta:
        model = Book
        fields = ["id", "title", "author", "author_name", "genre", "published_date"]


class BookLoanSerializer(serializers.ModelSerializer):
    user_email = serializers.ReadOnlyField(source="user.email")
    book_title = serializers.ReadOnlyField(source="book.title")

    class Meta:
        model = BookLoan
        fields = [
            "id",
            "user",
            "user_email",
            "book",
            "book_title",
            "borrowed_at",
            "returned_at",
            "is_returned",
        ]
        read_only_fields = (
            "user",
            "borrowed_at",
        )
