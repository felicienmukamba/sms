from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import CourseAssignment, TimeSlotDistribution
from .serializers import CourseAssignmentSerializer, TimeSlotDistributionSerializer

# --- ViewSets pour la Planification de l'Enseignement ---

class CourseAssignmentViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des affectations d'enseignants aux cours et classes.
    """
    # Optimisation des requêtes
    queryset = CourseAssignment.objects.all().select_related(
        'teacher', 'course', 'classe', 'academic_year'
    ).order_by('academic_year', 'classe', 'course')
    
    serializer_class = CourseAssignmentSerializer
    permission_classes = [IsAuthenticated]
    
    # Filtrage essentiel
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['teacher', 'course', 'classe', 'academic_year', 'is_main_teacher']


class TimeSlotDistributionViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion de la charge horaire et du coefficient des cours affectés.
    """
    # Optimisation des requêtes
    queryset = TimeSlotDistribution.objects.all().select_related('assignment')
    
    serializer_class = TimeSlotDistributionSerializer
    permission_classes = [IsAuthenticated]
    
    # Filtrage par l'ID de l'affectation
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['assignment']