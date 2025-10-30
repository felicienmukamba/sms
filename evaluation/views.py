from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Grade, Result, Conduct, ResitExam
from .serializers import GradeSerializer, ResultSerializer, ConductSerializer, ResitExamSerializer
from django_filters.rest_framework import DjangoFilterBackend

class GradeViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des notes individuelles.
    Permet le filtrage par étudiant, cours et épreuve.
    """
    queryset = Grade.objects.all().select_related('student', 'course', 'assessment', 'academic_year')
    serializer_class = GradeSerializer
    permission_classes = [IsAuthenticated]
    # Ajout du filtrage pour faciliter la recherche de notes
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'course', 'assessment', 'academic_year']

class ResultViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des résultats agrégés (Bulletins).
    """
    queryset = Result.objects.all().select_related('student', 'academic_year')
    serializer_class = ResultSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'academic_year', 'assessment_name']


class ConductViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des appréciations de conduite.
    """
    queryset = Conduct.objects.all().select_related('student', 'assessment', 'academic_year')
    serializer_class = ConductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'assessment', 'academic_year']


class ResitExamViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des examens de repêchage (rattrapage).
    """
    queryset = ResitExam.objects.all().select_related('student', 'course', 'academic_year')
    serializer_class = ResitExamSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'course', 'academic_year']