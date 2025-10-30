from django.db import models
from django.utils.translation import gettext_lazy as _

class Option(models.Model):
    designation = models.CharField(
        max_length=50, 
        unique=True,
        verbose_name=_("Option/Filière")
    )
    # Ex: Technique, Humanitaire, Commerciale
    type_option = models.CharField(
        max_length=50,
        verbose_name=_("Type d'Enseignement")
    ) 
    
    class Meta:
        verbose_name = _("Option")
        verbose_name_plural = _("Options")
    
    def __str__(self):
        return self.designation
    
class Class(models.Model):
    designation = models.CharField(
        max_length=50,
        verbose_name=_("Désignation de la Classe")
    ) # Ex: 1ère, 2ème, 3ème
    
    # Clé étrangère vers l'Option
    option = models.ForeignKey(
        Option, 
        on_delete=models.PROTECT, 
        related_name='classes',
        verbose_name=_("Option")
    )
    
    # Clé étrangère vers l'utilisateur (titulaire de classe)
    titulaire = models.ForeignKey(
        'core.User', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='taught_classes',
        verbose_name=_("Professeur Titulaire")
    )
    
    class Meta:
        verbose_name = _("Classe")
        verbose_name_plural = _("Classes")
        # Une classe et son option doivent être uniques (ex: on n'a qu'une seule '4e Commerciale')
        unique_together = ('designation', 'option')

    def __str__(self):
        return f"{self.designation} {self.option}"


## 2. Structure des Cours et Domaines
class Domain(models.Model): # Domaine
    designation = models.CharField(
        max_length=55,
        verbose_name=_("Domaine d'Étude")
    )
    # Domaine Parent (pour la hiérarchie: ex: Science > Physique)
    parent_domain = models.ForeignKey(
        "self", 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='sub_domains',
        verbose_name=_("Domaine Parent")
    )
    
    class Meta:
        verbose_name = _("Domaine")
        verbose_name_plural = _("Domaines")
        
    def __str__(self):
        return self.designation

class Course(models.Model): # Cours
    designation = models.CharField(
        max_length=100, 
        unique=True,
        verbose_name=_("Nom du Cours")
    )
    domain = models.ForeignKey(
        Domain, 
        on_delete=models.CASCADE, 
        blank=True, 
        null=True, 
        related_name='courses',
        verbose_name=_("Domaine associé")
    )
    
    class Meta:
        verbose_name = _("Cours")
        verbose_name_plural = _("Cours")
        
    def __str__(self):
        return self.designation


## 3. Structure d'Évaluation (Catégorie, Semestre, Épreuve)
class Category(models.Model): # Catégorie (Ex: Périodique, Examen)
    designation = models.CharField(
        max_length=50,
        verbose_name=_("Catégorie d'Évaluation")
    )
    
    class Meta:
        verbose_name = _("Catégorie")
        verbose_name_plural = _("Catégories")
        
    def __str__(self):
        return self.designation

class Semester(models.Model):
    intitule = models.CharField(
        max_length=50,
        verbose_name=_("Semestre/Trimestre")
    )
    
    class Meta:
        verbose_name = _("Semestre")
        verbose_name_plural = _("Semestres")
        
    def __str__(self):
        return self.intitule

class Assessment(models.Model): # Épreuve (Ex: 1ère Période, Examen du 1er Semestre)
    intitule = models.CharField(
        max_length=50,
        verbose_name=_("Intitulé de l'Épreuve")
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='assessments',
        verbose_name=_("Catégorie")
    )
    semester = models.ForeignKey(
        Semester, 
        on_delete=models.CASCADE, 
        related_name='assessments',
        verbose_name=_("Semestre")
    )
    actif = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = _("Épreuve")
        verbose_name_plural = _("Épreuves")
        
    def __str__(self):
        return self.intitule


## 4. Pondération (Weight)
class Weight(models.Model): # Ponderer (Le max que vaut un cours pour une épreuve dans une classe)
    max_score = models.IntegerField(
        default=0,
        verbose_name=_("Score Maximal")
    )
    
    # La classe concernée
    class_obj = models.ForeignKey(
        Class, 
        on_delete=models.PROTECT, 
        related_name='weights',
        verbose_name=_("Classe")
    )
    
    # Le cours concerné
    course = models.ForeignKey(
        Course, 
        on_delete=models.PROTECT, 
        related_name='weights',
        verbose_name=_("Cours")
    )
    
    # La catégorie d'évaluation concernée (ex: Max pour un examen)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='weights',
        verbose_name=_("Catégorie")
    )

    class Meta:
        verbose_name = _("Pondération")
        verbose_name_plural = _("Pondérations")
        # Une classe ne peut pas avoir deux pondérations différentes pour le même cours/catégorie
        unique_together = ('class_obj', 'course', 'category') 
        
    def __str__(self):
        return f"Max {self.max_score}pts pour {self.course} en {self.class_obj} ({self.category})"