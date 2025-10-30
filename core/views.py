from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Institution, AcademicYear, User
from .serializers import InstitutionSerializer, AcademicYearSerializer, UserSerializer

# Vous pouvez définir des permissions spécifiques pour chaque ViewSet

class InstitutionViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les institutions (Création, Lecture, Mise à jour, Suppression).
    """
    queryset = Institution.objects.all()
    serializer_class = InstitutionSerializer
    # Permission par défaut : Seuls les utilisateurs connectés peuvent y accéder
    permission_classes = [IsAuthenticated] 

class AcademicYearViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les années académiques.
    """
    queryset = AcademicYear.objects.all().order_by('-debutAnnee') # Trie par année la plus récente
    serializer_class = AcademicYearSerializer
    permission_classes = [IsAuthenticated]
    
class UserViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les utilisateurs du système.
    """
    # Utilise select_related pour optimiser les requêtes vers la table Institution
    queryset = User.objects.all().select_related('institution').order_by('noms')
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    
    # Facultatif: Permet le filtrage des utilisateurs via l'URL (Ex: /users/?user_role=ENSEIGNANT)
    filterset_fields = ['user_role', 'institution', 'is_active', 'is_staff']
    
    # Vous pouvez surcharger get_permissions ici si vous voulez permettre la création 
    # de nouveaux comptes sans être connecté (ex: self-registration), mais IsAuthenticated
    # est plus sûr pour un système interne.