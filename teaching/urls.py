from rest_framework.routers import DefaultRouter
from .views import CourseAssignmentViewSet, TimeSlotDistributionViewSet

router = DefaultRouter()

router.register(r'assignments', CourseAssignmentViewSet, basename='course-assignment')
router.register(r'timeslot-distributions', TimeSlotDistributionViewSet, basename='timeslot-distribution')

urlpatterns = router.urls