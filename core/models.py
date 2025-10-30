from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

class Institution(models.Model):
    designation = models.CharField(max_length=100, unique=True, verbose_name=_("Désignation Complète"))
    code = models.CharField(max_length=10, unique=True, verbose_name=_("Code d'Identification"))
    adresse = models.CharField(max_length=200, null=True, blank=True)
    contact = models.CharField(max_length=50, null=True, blank=True)
    logo = models.ImageField(upload_to='institution_logos/', default='default.png', verbose_name=_("Logo"))
    
    class Meta:
        verbose_name = _("Institution")
        verbose_name_plural = _("Institutions")
        
    def __str__(self):
        return self.designation

class AcademicYear(models.Model):
    libelle = models.CharField(max_length=50, unique=True, verbose_name=_("Libellé (Ex: 2024-2025)"))
    actif = models.BooleanField(default=True, verbose_name=_("Année Active"))
    debutAnnee = models.DateField(verbose_name=_("Début de l'Année"))
    finAnnee = models.DateField(null=True, blank=True, verbose_name=_("Fin de l'Année"))
    
    class Meta:
        verbose_name = _("Année Scolaire")
        verbose_name_plural = _("Années Scolaires")
        
    def __str__(self):
        return self.libelle


class UserAccountManager(BaseUserManager):
    def create_user(self, login, noms, institution=None, password=None, **extra_fields):
        if not login:
            raise ValueError(_('L\'utilisateur doit avoir un login'))
        
        user = self.model(
            login=self.normalize_email(login), 
            noms=noms, 
            institution=institution,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, login, noms, password, institution=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_role', 'SUPERUSER') 
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
            
        return self.create_user(login, noms, institution, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    
    # Définition des Rôles Spécifiques
    USER_ROLES = (
        ('PROMOTEUR', 'Promoteur'),
        ('PREFET', 'Préfet'),
        ('COMPTABLE', 'Comptable'),
        ('PERCEPTRICE', 'Perceptrice/Caissière'),
        ('ENSEIGNANT', 'Enseignant'),
        ('AUTRE', 'Autre Personnel'),
        ('SUPERUSER', 'Super Utilisateur'),
    )
    
    # 1. Champs d'Identification et d'Authentification
    noms = models.CharField(max_length=100, verbose_name=_("Nom et Postnom"))
    login = models.CharField(max_length=50, unique=True, verbose_name=_("Login/Identifiant Unique"))
    
    # 2. Champs de Contact et Personnel
    email = models.EmailField(max_length=100, unique=True, null=True, blank=True, verbose_name=_("Adresse e-mail"))
    telephone = models.CharField(max_length=20, null=True, blank=True, verbose_name=_("Numéro de Téléphone"))
    adresse = models.CharField(max_length=200, null=True, blank=True, verbose_name=_("Adresse Résidentielle"))

    # 3. Champs Professionnels (Grade, Rôle, Institution)
    GRADE_CHOICES = (
        ('L1', 'Licencié'),
        ('M2', 'Master'),
        ('PHD', 'Doctorat'),
        ('A1', 'Gradué A1'),
        ('A2', 'Diplômé A2'),
    )
    
    grade = models.CharField(
        max_length=10, 
        choices=GRADE_CHOICES, 
        null=True, 
        blank=True,
        verbose_name=_("Grade Académique/Titre")
    )
    
    user_role = models.CharField(
        max_length=20, 
        choices=USER_ROLES, 
        default='ENSEIGNANT', 
        verbose_name=_("Rôle de l'Utilisateur")
    )
    
    institution = models.ForeignKey(
        Institution, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='users',
        verbose_name=_("Institution Associée")
    )
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserAccountManager()
    
    USERNAME_FIELD = "login"
    REQUIRED_FIELDS = ["noms"]

    class Meta:
        verbose_name = _("Utilisateur")
        verbose_name_plural = _("Utilisateurs")

    def __str__(self):
        return f"{self.noms} ({self.get_user_role_display()})"