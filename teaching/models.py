from django.db import models
from django.utils.translation import gettext_lazy as _

class CourseAssignment(models.Model):
    """
    Associe un enseignant à un cours et à une classe spécifique pour une année académique.
    Ceci est le cœur de la planification du personnel enseignant.
    """
    teacher = models.ForeignKey(
        'core.User', 
        on_delete=models.PROTECT, 
        related_name='assigned_courses',
        limit_choices_to={'user_role': 'ENSEIGNANT'}, 
        verbose_name=_("Enseignant Affecté")
    )
    course = models.ForeignKey(
        'academics.Course', 
        on_delete=models.PROTECT, 
        related_name='assignments',
        verbose_name=_("Cours")
    )
    classe = models.ForeignKey(
        'academics.Class', 
        on_delete=models.PROTECT, 
        related_name='course_assignments',
        verbose_name=_("Classe")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', 
        on_delete=models.CASCADE, 
        related_name='course_assignments',
        verbose_name=_("Année Académique")
    )
    
    is_main_teacher = models.BooleanField(
        default=True,
        verbose_name=_("Enseignant Principal du Cours")
    )

    class Meta:
        verbose_name = _("Affectation de Cours")
        verbose_name_plural = _("Affectations de Cours")
        unique_together = ('teacher', 'course', 'classe', 'academic_year')
        
    def __str__(self):
        return f"{self.teacher.noms} enseigne {self.course} en {self.classe} ({self.academic_year})"

class TimeSlotDistribution(models.Model):
    """
    Définit la charge horaire ou la pondération réelle d'un cours pour une classe.
    Cette information est souvent nécessaire pour l'établissement des emplois du temps.
    """
    
    assignment = models.OneToOneField(
        CourseAssignment, 
        on_delete=models.CASCADE, 
        primary_key=True,
        verbose_name=_("Affectation de Cours")
    )
    
    hours_per_week = models.PositiveSmallIntegerField(
        default=2,
        verbose_name=_("Heures de Cours par Semaine")
    )
    
    coefficient = models.PositiveSmallIntegerField(
        default=1,
        verbose_name=_("Coefficient du Cours")
    )
    
    class Meta:
        verbose_name = _("Distribution Horaire")
        verbose_name_plural = _("Distributions Horaires")
        
    def __str__(self):
        return f"{self.assignment} - {self.hours_per_week}h/sem (Coef: {self.coefficient})"