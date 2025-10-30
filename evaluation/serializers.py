from rest_framework import serializers
from .models import Grade, Result, Conduct, ResitExam

# --- Serializer de base pour l'évaluation individuelle (Note) ---
class GradeSerializer(serializers.ModelSerializer):
    # Champs Read-Only pour afficher la désignation au lieu de l'ID
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    course_designation = serializers.CharField(source='course.designation', read_only=True)
    assessment_name = serializers.CharField(source='assessment.designation', read_only=True)
    
    class Meta:
        model = Grade
        fields = [
            'id', 'student', 'student_noms', 
            'course', 'course_designation', 
            'assessment', 'assessment_name', 
            'academic_year', 
            'value'
        ]
        read_only_fields = ('id', 'student_noms', 'course_designation', 'assessment_name')

# --- Serializer pour le Bulletin / Résultat Agrégé ---
class ResultSerializer(serializers.ModelSerializer):
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    
    class Meta:
        model = Result
        fields = [
            'id', 'student', 'student_noms', 'academic_year', 
            'assessment_name', 'percentage', 'decision', 
            'place', 'file_attachment'
        ]
        read_only_fields = ('id', 'student_noms')
        
# --- Serializer pour la Conduite ---
class ConductSerializer(serializers.ModelSerializer):
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    assessment_name = serializers.CharField(source='assessment.designation', read_only=True)
    conduct_display = serializers.CharField(source='get_value_display', read_only=True)
    
    class Meta:
        model = Conduct
        fields = [
            'id', 'student', 'student_noms', 'assessment', 'assessment_name', 
            'academic_year', 'value', 'conduct_display'
        ]
        read_only_fields = ('id', 'student_noms', 'assessment_name', 'conduct_display')

# --- Serializer pour l'Examen de Repêchage ---
class ResitExamSerializer(serializers.ModelSerializer):
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    course_designation = serializers.CharField(source='course.designation', read_only=True)
    
    class Meta:
        model = ResitExam
        fields = [
            'id', 'student', 'student_noms', 
            'course', 'course_designation', 
            'academic_year', 'percentage'
        ]
        read_only_fields = ('id', 'student_noms', 'course_designation')