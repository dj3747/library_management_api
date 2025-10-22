from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet, BookViewSet, BookLoanViewSet

router = DefaultRouter()
router.register(r"authors", AuthorViewSet)
router.register(r"books", BookViewSet)
router.register(r"loans", BookLoanViewSet)

urlpatterns = router.urls
