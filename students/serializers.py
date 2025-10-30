from rest_framework import serializers
from .models import Parent, Student, Enrollment

# --- 1. Serializer pour le modèle Parent ---
class ParentSerializer(serializers.ModelSerializer):
    genre_display = serializers.CharField(source='get_genre_display', read_only=True)
    
    class Meta:
        model = Parent
        fields = [
            'id', 'noms', 'telephone', 'profession', 'adresse', 
            'email', 'genre', 'genre_display'
        ]
        read_only_fields = ('id', 'genre_display')

# --- 2. Serializer pour le modèle Student ---
class StudentSerializer(serializers.ModelSerializer):
    # Champs Read-Only pour afficher les données des FK
    institution_designation = serializers.CharField(source='institution.designation', read_only=True)
    parent_principal_noms = serializers.CharField(source='parent_principal.noms', read_only=True)
    genre_display = serializers.CharField(source='get_genre_display', read_only=True)

    class Meta:
        model = Student
        fields = [
            'id', 'noms', 'matricule', 'date_naissance', 'lieu_naissance', 
            'genre', 'genre_display', 'institution', 'institution_designation', 
            'is_active', 'date_admission', 'parent_principal', 
            'parent_principal_noms', 'adresse_residence'
        ]
        read_only_fields = ('id', 'genre_display', 'institution_designation', 'parent_principal_noms', 'date_admission')

# --- 3. Serializer pour le modèle Enrollment (Inscription) ---
class EnrollmentSerializer(serializers.ModelSerializer):
    # Champs Read-Only pour afficher les données des FK
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    academic_year_libelle = serializers.CharField(source='academic_year.libelle', read_only=True)
    # Assurez-vous d'avoir une désignation dans votre modèle academics.Classe
    classe_designation = serializers.CharField(source='classe.designation', read_only=True) 

    class Meta:
        model = Enrollment
        fields = [
            'id', 'student', 'student_noms', 
            'classe', 'classe_designation', 
            'academic_year', 'academic_year_libelle', 
            'date_enrollment'
        ]
        read_only_fields = ('id', 'student_noms', 'academic_year_libelle', 'classe_designation', 'date_enrollment')