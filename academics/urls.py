from rest_framework.routers import DefaultRouter
from .views import (
    OptionViewSet, ClassViewSet, DomainViewSet, CourseViewSet, 
    CategoryViewSet, SemesterViewSet, AssessmentViewSet, WeightViewSet
)

router = DefaultRouter()

# 1. Organisation
router.register(r'options', OptionViewSet, basename='option')
router.register(r'classes', ClassViewSet, basename='class')

# 2. Cours
router.register(r'domains', DomainViewSet, basename='domain')
router.register(r'courses', CourseViewSet, basename='course')

# 3. Évaluation
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'semesters', SemesterViewSet, basename='semester')
router.register(r'assessments', AssessmentViewSet, basename='assessment')

# 4. Pondération
router.register(r'weights', WeightViewSet, basename='weight')

urlpatterns = router.urls