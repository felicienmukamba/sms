from rest_framework import serializers
from .models import CourseAssignment, TimeSlotDistribution

# --- 1. Serializer pour le modèle CourseAssignment ---
class CourseAssignmentSerializer(serializers.ModelSerializer):
    # Champs Read-Only pour afficher les données des FK
    teacher_noms = serializers.CharField(source='teacher.noms', read_only=True)
    course_designation = serializers.CharField(source='course.designation', read_only=True)
    classe_designation = serializers.CharField(source='classe.designation', read_only=True)
    academic_year_libelle = serializers.CharField(source='academic_year.libelle', read_only=True)

    class Meta:
        model = CourseAssignment
        fields = [
            'id', 'teacher', 'teacher_noms', 'course', 'course_designation', 
            'classe', 'classe_designation', 'academic_year', 'academic_year_libelle', 
            'is_main_teacher'
        ]
        read_only_fields = (
            'id', 'teacher_noms', 'course_designation', 
            'classe_designation', 'academic_year_libelle'
        )

# --- 2. Serializer pour le modèle TimeSlotDistribution ---
class TimeSlotDistributionSerializer(serializers.ModelSerializer):
    # Champ Read-Only pour les détails de l'affectation parente
    assignment_details = CourseAssignmentSerializer(source='assignment', read_only=True)

    class Meta:
        model = TimeSlotDistribution
        # Note : 'assignment' est la clé primaire, elle est donc incluse
        fields = [
            'assignment', 'assignment_details', 
            'hours_per_week', 'coefficient'
        ]
        read_only_fields = ('assignment_details',) 
        # L'ID de l'affectation (assignment) est requis pour la création/mise à jour