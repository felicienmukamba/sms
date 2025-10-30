from rest_framework.routers import DefaultRouter
from .views import GradeViewSet, ResultViewSet, ConductViewSet, ResitExamViewSet

router = DefaultRouter()

router.register(r'grades', GradeViewSet, basename='grade')
router.register(r'results', ResultViewSet, basename='result')
router.register(r'conducts', ConductViewSet, basename='conduct')
router.register(r'resit-exams', ResitExamViewSet, basename='resit-exam')

urlpatterns = router.urls