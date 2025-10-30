from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import (
    Option, Class, Domain, Course, Category, 
    Semester, Assessment, Weight
)
from .serializers import (
    OptionSerializer, ClassSerializer, DomainSerializer, CourseSerializer, 
    CategorySerializer, SemesterSerializer, AssessmentSerializer, WeightSerializer
)

# --- 1. Organisation Académique (Options & Classes) ---

class OptionViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des options/filières. """
    queryset = Option.objects.all().order_by('designation')
    serializer_class = OptionSerializer
    permission_classes = [IsAuthenticated]


class ClassViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des classes et de leur titulaire. """
    queryset = Class.objects.all().select_related('option', 'titulaire').order_by('option', 'designation')
    serializer_class = ClassSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['option', 'titulaire']

# --- 2. Structure des Cours et Domaines ---

class DomainViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des domaines d'étude. """
    queryset = Domain.objects.all().select_related('parent_domain').order_by('designation')
    serializer_class = DomainSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['parent_domain']


class CourseViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des cours. """
    queryset = Course.objects.all().select_related('domain').order_by('designation')
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['domain']

# --- 3. Structure d'Évaluation (Catégorie, Semestre, Épreuve) ---

class CategoryViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des catégories d'évaluation (Période, Examen). """
    queryset = Category.objects.all().order_by('designation')
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

class SemesterViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des semestres/trimestres. """
    queryset = Semester.objects.all().order_by('intitule')
    serializer_class = SemesterSerializer
    permission_classes = [IsAuthenticated]

class AssessmentViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des épreuves (ex: 1ère Période, Examen). """
    queryset = Assessment.objects.all().select_related('category', 'semester').order_by('semester', 'intitule')
    serializer_class = AssessmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'semester', 'actif']

# --- 4. Pondération ---

class WeightViewSet(viewsets.ModelViewSet):
    """ API pour la gestion de la pondération des cours par classe/catégorie. """
    queryset = Weight.objects.all().select_related('class_obj', 'course', 'category').order_by('class_obj', 'course')
    serializer_class = WeightSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['class_obj', 'course', 'category']