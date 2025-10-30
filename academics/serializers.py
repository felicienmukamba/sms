from rest_framework import serializers
from .models import (
    Option, Class, Domain, Course, Category, 
    Semester, Assessment, Weight
)

# --- 1. Organisation Académique (Options & Classes) ---

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = '__all__'
        read_only_fields = ('id',)

class ClassSerializer(serializers.ModelSerializer):
    # Champs Read-Only pour les clés étrangères
    option_designation = serializers.CharField(source='option.designation', read_only=True)
    titulaire_noms = serializers.CharField(source='titulaire.noms', read_only=True)
    
    class Meta:
        model = Class
        fields = [
            'id', 'designation', 'option', 'option_designation', 
            'titulaire', 'titulaire_noms'
        ]
        read_only_fields = ('id', 'option_designation', 'titulaire_noms')

# --- 2. Structure des Cours et Domaines ---

class DomainSerializer(serializers.ModelSerializer):
    # Gestion de la hiérarchie : Afficher le nom du domaine parent
    parent_domain_designation = serializers.CharField(source='parent_domain.designation', read_only=True)
    
    class Meta:
        model = Domain
        fields = [
            'id', 'designation', 'parent_domain', 'parent_domain_designation'
        ]
        read_only_fields = ('id', 'parent_domain_designation')


class CourseSerializer(serializers.ModelSerializer):
    domain_designation = serializers.CharField(source='domain.designation', read_only=True)
    
    class Meta:
        model = Course
        fields = ['id', 'designation', 'domain', 'domain_designation']
        read_only_fields = ('id', 'domain_designation')

# --- 3. Structure d'Évaluation (Catégorie, Semestre, Épreuve) ---

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ('id',)

class SemesterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Semester
        fields = '__all__'
        read_only_fields = ('id',)

class AssessmentSerializer(serializers.ModelSerializer):
    category_designation = serializers.CharField(source='category.designation', read_only=True)
    semester_intitule = serializers.CharField(source='semester.intitule', read_only=True)
    
    class Meta:
        model = Assessment
        fields = [
            'id', 'intitule', 'category', 'category_designation', 
            'semester', 'semester_intitule', 'actif'
        ]
        read_only_fields = ('id', 'category_designation', 'semester_intitule')

# --- 4. Pondération ---

class WeightSerializer(serializers.ModelSerializer):
    class_designation = serializers.CharField(source='class_obj.designation', read_only=True)
    course_designation = serializers.CharField(source='course.designation', read_only=True)
    category_designation = serializers.CharField(source='category.designation', read_only=True)
    
    class Meta:
        model = Weight
        fields = [
            'id', 'max_score', 'class_obj', 'class_designation', 
            'course', 'course_designation', 'category', 'category_designation'
        ]
        read_only_fields = ('id', 'class_designation', 'course_designation', 'category_designation')