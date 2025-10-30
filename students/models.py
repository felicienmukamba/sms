from django.db import models
from django.utils.translation import gettext_lazy as _

class Parent(models.Model):
    """
    Enregistre les informations d'un parent ou tuteur légal.
    """
    SEX_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    noms = models.CharField(max_length=150, verbose_name=_("Nom et Postnom"))
    telephone = models.CharField(max_length=20, unique=True, verbose_name=_("Numéro de Téléphone (Contact Principal)"))
    profession = models.CharField(max_length=100, null=True, blank=True, verbose_name=_("Profession"))
    adresse = models.CharField(max_length=200, null=True, blank=True, verbose_name=_("Adresse de Résidence"))
    email = models.EmailField(max_length=100, null=True, blank=True, verbose_name=_("Adresse e-mail"))
    genre = models.CharField(max_length=1, choices=SEX_CHOICES, default='M', verbose_name=_("Genre"))

    class Meta:
        verbose_name = _("Parent / Tuteur")
        verbose_name_plural = _("Parents / Tuteurs")
        
    def __str__(self):
        return self.noms

class Student(models.Model):
    """
    Gère toutes les informations d'un élève.
    """
    SEX_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    
    noms = models.CharField(max_length=150, verbose_name=_("Nom, Postnom et Prénom"))
    matricule = models.CharField(max_length=20, unique=True, verbose_name=_("Matricule Unique de l'Élève"))
    date_naissance = models.DateField(verbose_name=_("Date de Naissance"))
    lieu_naissance = models.CharField(max_length=100, null=True, blank=True, verbose_name=_("Lieu de Naissance"))
    genre = models.CharField(max_length=1, choices=SEX_CHOICES, default='M', verbose_name=_("Genre"))
    
    institution = models.ForeignKey(
        'core.Institution', 
        on_delete=models.CASCADE, 
        related_name='students',
        verbose_name=_("Institution")
    )
    is_active = models.BooleanField(default=True, verbose_name=_("Actif (Non Retiré)"))
    date_admission = models.DateField(auto_now_add=True, verbose_name=_("Date d'Admission"))

    parent_principal = models.ForeignKey(
        Parent, 
        on_delete=models.PROTECT, 
        related_name='children',
        verbose_name=_("Parent/Tuteur Principal")
    )
    
    adresse_residence = models.CharField(
        max_length=200, 
        null=True, 
        blank=True, 
        verbose_name=_("Adresse de Résidence de l'Élève")
    )
    
    class Meta:
        verbose_name = _("Élève / Étudiant")
        verbose_name_plural = _("Élèves / Étudiants")
        
    def __str__(self):
        return f"{self.noms} ({self.matricule})"

class Enrollment(models.Model):
    """
    Associe un étudiant à une classe et à une année académique spécifique.
    C'est l'historique des classes d'un étudiant.
    """
    student = models.ForeignKey(
        Student, 
        on_delete=models.CASCADE, 
        related_name='enrollments',
        verbose_name=_("Élève")
    )
    classe = models.ForeignKey(
        'academics.Class', 
        on_delete=models.PROTECT, 
        related_name='enrollments',
        verbose_name=_("Classe Inscription")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.PROTECT, 
        related_name='enrollments',
        verbose_name=_("Année Académique")
    )
    
    date_enrollment = models.DateField(auto_now_add=True, verbose_name=_("Date d'Inscription"))
    
    class Meta:
        verbose_name = _("Inscription")
        verbose_name_plural = _("Inscriptions")
        unique_together = ('student', 'classe', 'academic_year')
        
    def __str__(self):
        return f"{self.student} inscrit en {self.classe} ({self.academic_year})"