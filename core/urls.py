from rest_framework.routers import DefaultRouter
from .views import InstitutionViewSet, AcademicYearViewSet, UserViewSet

router = DefaultRouter()

router.register(r'institutions', InstitutionViewSet, basename='institution')
router.register(r'academic-years', AcademicYearViewSet, basename='academic-year')
router.register(r'users', UserViewSet, basename='user')

urlpatterns = router.urls