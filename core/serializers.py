from rest_framework import serializers
from .models import Institution, AcademicYear, User
from django.utils.translation import gettext_lazy as _


# 1. Serializers pour les modèles de base
class InstitutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Institution
        fields = '__all__'
        read_only_fields = ('id',)

class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = '__all__'
        read_only_fields = ('id',)

# 2. Serializer pour le modèle User personnalisé
class UserSerializer(serializers.ModelSerializer):
    # Champ Read-Only pour afficher la désignation de l'institution au lieu de l'ID
    institution_designation = serializers.CharField(
        source='institution.designation', 
        read_only=True
    )
    # Champ Read-Only pour afficher le libellé complet du rôle
    role_display = serializers.CharField(
        source='get_user_role_display', 
        read_only=True
    )
    
    # Champ d'écriture pour la création de mot de passe
    password = serializers.CharField(
        write_only=True, 
        required=False,
        style={'input_type': 'password'},
        label=_("Mot de Passe")
    )

    class Meta:
        model = User
        # Champs que nous voulons exposer
        fields = [
            'id', 'noms', 'login', 'email', 'telephone', 'adresse', 'grade',
            'user_role', 'role_display', 'institution', 'institution_designation',
            'is_active', 'is_staff', 'date_joined', 'password'
        ]
        # Les champs qui ne sont que pour la lecture
        read_only_fields = ('id', 'role_display', 'institution_designation', 'date_joined')
        # Champs à exclure des requêtes GET (comme le password)
        extra_kwargs = {
            'password': {'write_only': True},
            'login': {'required': True}, # Assurer que le login est toujours requis
        }

    def create(self, validated_data):
        # Logique pour gérer le mot de passe lors de la création d'un utilisateur
        password = validated_data.pop('password', None)
        user = User.objects.create(**validated_data)
        if password is not None:
            user.set_password(password)
            user.save()
        return user

    def update(self, instance, validated_data):
        # Logique pour gérer le mot de passe lors de la mise à jour
        password = validated_data.pop('password', None)
        if password is not None:
            instance.set_password(password)
        
        return super().update(instance, validated_data)