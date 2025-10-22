from rest_framework import viewsets, permissions, filters
from .models import Author, Book, BookLoan
from .serializers import AuthorSerializer, BookSerializer, BookLoanSerializer


class AuthorViewSet(viewsets.ModelViewSet):
    """CRUD для авторов."""

    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BookViewSet(viewsets.ModelViewSet):
    """CRUD для книг + поиск."""

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "author__name", "genre"]


class BookLoanViewSet(viewsets.ModelViewSet):
    """Управление выдачами книг."""

    queryset = BookLoan.objects.all()
    serializer_class = BookLoanSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        """Автоматически подставляем текущего пользователя."""
        serializer.save(user=self.request.user)
