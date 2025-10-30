from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Parent, Student, Enrollment
from .serializers import ParentSerializer, StudentSerializer, EnrollmentSerializer

# --- ViewSets pour les entités Élèves ---

class ParentViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des parents/tuteurs légaux.
    """
    queryset = Parent.objects.all().order_by('noms')
    serializer_class = ParentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['telephone', 'genre']


class StudentViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion complète des informations des étudiants.
    """
    # Utilisation de select_related pour optimiser la récupération des données FK
    queryset = Student.objects.all().select_related('institution', 'parent_principal').order_by('noms')
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['institution', 'is_active', 'parent_principal', 'genre']


class EnrollmentViewSet(viewsets.ModelViewSet):
    """
    API pour la gestion des inscriptions (historique des classes).
    """
    queryset = Enrollment.objects.all().select_related('student', 'classe', 'academic_year').order_by('-date_enrollment')
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    # Filtrage essentiel pour trouver les élèves d'une classe donnée ou l'historique d'un élève
    filterset_fields = ['student', 'classe', 'academic_year']