from rest_framework.routers import DefaultRouter
from .views import ParentViewSet, StudentViewSet, EnrollmentViewSet

router = DefaultRouter()

router.register(r'parents', ParentViewSet, basename='parent')
router.register(r'students', StudentViewSet, basename='student')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

urlpatterns = router.urls