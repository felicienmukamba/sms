from django.db import models
from django.utils.translation import gettext_lazy as _

class Grade(models.Model):
    """
    Représente la note obtenue par un étudiant pour une épreuve dans un cours donné.
    """
    course = models.ForeignKey(
        'academics.Course', 
        on_delete=models.CASCADE, 
        related_name='grades',
        verbose_name=_("Cours")
    )
    assessment = models.ForeignKey(
        'academics.Assessment', 
        on_delete=models.CASCADE, 
        related_name='grades',
        verbose_name=_("Épreuve")
    )
    student = models.ForeignKey(
        'students.Student', 
        on_delete=models.CASCADE, 
        related_name='grades',
        verbose_name=_("Étudiant")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.CASCADE, 
        related_name='grades',
        verbose_name=_("Année Académique")
    )
    
    value = models.IntegerField(default=0, verbose_name=_("Note Obtenue"))

    class Meta:
        verbose_name = _("Note / Cote")
        verbose_name_plural = _("Notes / Cotes")
        unique_together = ('course', 'assessment', 'student', 'academic_year')
        
    def __str__(self):
        return f"{self.student} - {self.course} ({self.value})"


class Result(models.Model):
    """
    Représente le résultat final (équivalent au bulletin) d'un étudiant 
    pour une période d'évaluation donnée (ex: Semestre).
    """
    student = models.ForeignKey(
        'students.Student', 
        on_delete=models.CASCADE, 
        related_name='results',
        verbose_name=_("Étudiant")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.CASCADE, 
        related_name='results',
        verbose_name=_("Année Académique")
    )
    
    assessment_name = models.CharField(
        max_length=50, 
        verbose_name=_("Nom de l'Évaluation Périodique")
    ) 
    
    percentage = models.DecimalField(
        default=0.0, 
        max_digits=5, 
        decimal_places=2,
        verbose_name=_("Pourcentage Total (%)")
    )
    decision = models.CharField(
        max_length=100, 
        null=True, 
        blank=True,
        verbose_name=_("Décision (Admis, Refusé, etc.)")
    )
    place = models.IntegerField(
        null=True, 
        blank=True,
        verbose_name=_("Place/Rang")
    )
    
    # Fichier du bulletin généré (PDF, etc.)
    file_attachment = models.FileField(
        null=True, 
        blank=True, 
        upload_to='bulletins/',
        verbose_name=_("Fichier du Bulletin")
    )

    class Meta:
        verbose_name = _("Résultat / Bulletin")
        verbose_name_plural = _("Résultats / Bulletins")
        unique_together = ('student', 'academic_year', 'assessment_name') 
        
    def __str__(self):
        return f"Résultat {self.assessment_name} - {self.student}"


class Conduct(models.Model):
    """
    Enregistre l'appréciation de la conduite (ex: TB, B, M) d'un étudiant 
    pour une période d'évaluation.
    """
    CONDUCT_CHOICES = (
        ('E', 'Excellent'),
        ('TB', 'Très Bien'),
        ('B', 'Bien'),
        ('M', 'Moyen'),
        ('I', 'Insuffisant'),
    )
    
    value = models.CharField(
        max_length=3, 
        choices=CONDUCT_CHOICES, 
        default="TB",
        verbose_name=_("Appréciation de la Conduite")
    )
    
    student = models.ForeignKey(
        'students.Student', 
        on_delete=models.CASCADE, 
        related_name='conduct_records',
        verbose_name=_("Étudiant")
    )
    assessment = models.ForeignKey(
        'academics.Assessment', 
        on_delete=models.CASCADE, 
        related_name='conduct_records',
        verbose_name=_("Épreuve/Période")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.CASCADE, 
        null=True, 
        related_name='conduct_records',
        verbose_name=_("Année Académique")
    )
    
    class Meta:
        verbose_name = _("Conduite")
        verbose_name_plural = _("Conduites")
        unique_together = ('student', 'assessment', 'academic_year')

    def __str__(self):
        return f"Conduite de {self.student} ({self.get_value_display()})"

class ResitExam(models.Model):
    """
    Enregistre les notes obtenues lors des examens de rattrapage/repêchage.
    """
    course = models.ForeignKey(
        'academics.Course', 
        on_delete=models.CASCADE,
        verbose_name=_("Cours de Repêchage")
    )
    percentage = models.IntegerField(
        null=True,
        verbose_name=_("Pourcentage Obtenu")
    )
    student = models.ForeignKey(
        'students.Student', 
        on_delete=models.CASCADE,
        verbose_name=_("Étudiant")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.CASCADE,
        verbose_name=_("Année Académique")
    )
    
    class Meta:
        verbose_name = _("Examen de Repêchage")
        verbose_name_plural = _("Examens de Repêchage")
        unique_together = ('student', 'course', 'academic_year')

    def __str__(self):
        return f"Repêchage {self.course} par {self.student}"