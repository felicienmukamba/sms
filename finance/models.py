from django.db import models
from django.utils.translation import gettext_lazy as _

class Account(models.Model):
    """
    Représente un compte du Plan Comptable Général OHADA (PCG-OHADA).
    Exemples: 571 (Caisse), 701 (Vente Marchandises/Frais), 411 (Clients/Élèves).
    """
    number = models.CharField(
        max_length=15, 
        unique=True, 
        verbose_name=_("Numéro de Compte (PCG-OHADA)")
    )
    title = models.CharField(
        max_length=200, 
        verbose_name=_("Intitulé du Compte")
    )
    
    class Meta:
        verbose_name = _("Compte Comptable (OHADA)")
        verbose_name_plural = _("Comptes Comptables (OHADA)")
        
    def __str__(self):
        return f"{self.number} - {self.title}"

class JournalEntry(models.Model):
    """
    Représente une écriture comptable unique (Débit ou Crédit) dans un journal.
    Elle fait partie d'une Transaction (écriture complète).
    """
    DEBIT = 'D'
    CREDIT = 'C'
    TYPE_CHOICES = [
        (DEBIT, 'Débit'),
        (CREDIT, 'Crédit'),
    ]
    
    account = models.ForeignKey(
        Account, 
        on_delete=models.PROTECT, 
        related_name='entries',
        verbose_name=_("Compte Affecté")
    )
    amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        verbose_name=_("Montant")
    )
    entry_type = models.CharField(
        max_length=1, 
        choices=TYPE_CHOICES,
        verbose_name=_("Type (Débit/Crédit)")
    )
    
    # Lien vers le modèle Transaction qui regroupe les Débits et Crédits
    transaction = models.ForeignKey(
        'Transaction',
        on_delete=models.CASCADE,
        related_name='entries',
        verbose_name=_("Transaction Associée")
    )

    class Meta:
        verbose_name = _("Écriture de Journal")
        verbose_name_plural = _("Écritures de Journal")
        
    def __str__(self):
        return f"{self.get_entry_type_display()} {self.amount} sur {self.account.number}"

class Transaction(models.Model):
    """
    Représente une opération comptable complète (Écriture en partie double, ex: Recette ou Dépense).
    """
    TRANSACTION_TYPES = (
        ('REC', 'Recette (Encaissement)'),
        ('DEP', 'Dépense (Décaissement)'),
        ('SAL', 'Paiement Salaire'),
        ('AST', 'Acquisition Actif'),
        ('OTH', 'Autre Opération'),
    )
    
    date = models.DateTimeField(
        auto_now_add=True, 
        verbose_name=_("Date de l'Opération")
    )
    transaction_type = models.CharField(
        max_length=3, 
        choices=TRANSACTION_TYPES, 
        verbose_name=_("Type d'Opération")
    )
    description = models.TextField(verbose_name=_("Libellé de l'Opération"))
    # Agent qui a enregistré l'opération
    recorded_by = models.ForeignKey(
        'core.User', 
        on_delete=models.SET_NULL, 
        null=True, 
        verbose_name=_("Enregistré par")
    )

    class Meta:
        verbose_name = _("Transaction Comptable")
        verbose_name_plural = _("Transactions Comptables")
        
    def __str__(self):
        return f"Transaction {self.id}: {self.get_transaction_type_display()} le {self.date.strftime('%Y-%m-%d')}"

## 1. Modèles des Recettes (Adaptés pour l'intégration comptable)

class Fee(models.Model):
    """ Définit un type de frais. """
    designation = models.CharField(max_length=100, verbose_name=_("Désignation du Frais"))
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant Exigé"))
    academic_year = models.ForeignKey(
        'core.AcademicYear', on_delete=models.CASCADE, related_name='fees', verbose_name=_("Année Académique")
    )
    # L'intégration OHADA lie les frais à un compte de produits
    revenue_account = models.ForeignKey(
        Account, 
        on_delete=models.PROTECT, 
        limit_choices_to={'number__startswith': '7'}, # Compte de Produits (Classe 7)
        related_name='fee_revenues',
        verbose_name=_("Compte de Produits (OHADA)")
    )
    
    class Meta:
        verbose_name = _("Frais Scolaire")
        verbose_name_plural = _("Frais Scolaires")
        unique_together = ('designation', 'academic_year')
        
    def __str__(self):
        return f"{self.designation} ({self.amount} USD) - {self.academic_year}"

class Payment(models.Model):
    """ Enregistre un paiement spécifique effectué par un étudiant. """
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='payments', verbose_name=_("Étudiant Concerné"))
    fee = models.ForeignKey(Fee, on_delete=models.PROTECT, related_name='payments', verbose_name=_("Type de Frais Payé"))
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant Payé"))
    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date du Paiement"))
    reference_number = models.CharField(max_length=50, unique=True, null=True, blank=True, verbose_name=_("Numéro de Référence / Reçu"))
    collector = models.ForeignKey('core.User', on_delete=models.SET_NULL, null=True, related_name='collected_payments', verbose_name=_("Agent de Perception"))
    
    # Lien vers l'écriture comptable générée
    transaction = models.OneToOneField(
        Transaction, 
        on_delete=models.PROTECT, 
        null=True, 
        blank=True, 
        verbose_name=_("Opération Comptable")
    )
    
    class Meta:
        verbose_name = _("Paiement de Frais")
        verbose_name_plural = _("Paiements de Frais")
        indexes = [
            models.Index(fields=['student', 'date']),
        ]
        
    def __str__(self):
        return f"Paiement de {self.amount_paid} pour {self.student}"


## 2. Modèles des Dépenses (Décaissements) et Budget (Adaptés)

class ExpenseCategory(models.Model):
    """ Catégories de dépenses. """
    designation = models.CharField(max_length=100, unique=True, verbose_name=_("Catégorie de Dépense"))
    # L'intégration OHADA lie la catégorie à un compte de charges
    expense_account = models.ForeignKey(
        Account, 
        on_delete=models.PROTECT, 
        limit_choices_to={'number__startswith': '6'}, # Compte de Charges (Classe 6)
        related_name='category_expenses',
        verbose_name=_("Compte de Charges (OHADA)")
    )
    
    class Meta:
        verbose_name = _("Catégorie de Dépense")
        verbose_name_plural = _("Catégories de Dépenses")
        
    def __str__(self):
        return self.designation

class Budget(models.Model):
    """ Budgétisation par Catégorie. """
    category = models.ForeignKey(
        ExpenseCategory, on_delete=models.CASCADE, related_name='budgets', verbose_name=_("Catégorie Budgétisée")
    )
    academic_year = models.ForeignKey(
        'core.AcademicYear', on_delete=models.CASCADE, related_name='budgets', verbose_name=_("Année Académique")
    )
    allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name=_("Montant Alloué (Budget)"))
    
    class Meta:
        verbose_name = _("Budget Annuel")
        verbose_name_plural = _("Budgets Annuels")
        unique_together = ('category', 'academic_year')
        
    def __str__(self):
        return f"Budget {self.category} pour {self.academic_year}"

class FundRequest(models.Model):
    """ Workflow de Demande de Fonds. """
    STATUS_CHOICES = (
        ('PENDING', 'En Attente'),
        ('APPROVED', 'Approuvée'),
        ('REJECTED', 'Rejetée'),
        ('PAID', 'Payée (Décaissement Effectué)'),
    )
    requester = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='fund_requests', verbose_name=_("Demandeur"))
    category = models.ForeignKey(ExpenseCategory, on_delete=models.PROTECT, verbose_name=_("Catégorie de Dépense"))
    amount_requested = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant Demandé"))
    purpose = models.TextField(verbose_name=_("Motif de la Demande"))
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING', verbose_name=_("Statut"))
    date_requested = models.DateTimeField(auto_now_add=True)
    approved_by = models.ForeignKey('core.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_requests', verbose_name=_("Approuvé par"))
    
    class Meta:
        verbose_name = _("Demande de Fonds")
        verbose_name_plural = _("Demandes de Fonds")
        
    def __str__(self):
        return f"Demande {self.id} par {self.requester} ({self.amount_requested})"

class Expense(models.Model):
    """ Enregistre la dépense réelle (Décaissement)[cite: 20]. """
    EXPENSE_TYPE_CHOICES = (
        ('SUPPLIER', 'Fournisseur'),
        ('SALARY', 'Salaire / Personnel'),
        ('REFUND', 'Remboursement'),
        ('OTHER', 'Autre'),
    )

    type = models.CharField(max_length=10, choices=EXPENSE_TYPE_CHOICES, default='OTHER', verbose_name=_("Type de Dépense"))
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant Décaissé"))
    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date du Décaissement"))
    description = models.CharField(max_length=200, verbose_name=_("Description/Objet"))
    
    fund_request = models.OneToOneField(FundRequest, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("Demande de Fonds Associée"))
    category = models.ForeignKey(ExpenseCategory, on_delete=models.PROTECT, related_name='expenses', verbose_name=_("Catégorie Budgétaire"))
    disburser = models.ForeignKey('core.User', on_delete=models.SET_NULL, null=True, related_name='disbursed_expenses', verbose_name=_("Agent Décaissieur"))
    
    # Lien vers l'écriture comptable générée
    transaction = models.OneToOneField(
        Transaction, 
        on_delete=models.PROTECT, 
        null=True, 
        blank=True, 
        verbose_name=_("Opération Comptable")
    )
    
    class Meta:
        verbose_name = _("Dépense / Décaissement")
        verbose_name_plural = _("Dépenses / Décaissements")
        
    def __str__(self):
        return f"Dépense de {self.amount_paid} pour {self.description}"


## 3. Modèle des Actifs (Assets/Inventaire) (Adapté)

class Asset(models.Model):
    """ Enregistre et suit les actifs de l'école (Inventaire des équipements)[cite: 26]. """
    STATUS_CHOICES = (
        ('GOOD', 'Bon État'),
        ('REPAIR', 'Nécessite Réparation'),
        ('SCRAP', 'Mis au Rebut'),
    )
    
    name = models.CharField(max_length=100, verbose_name=_("Nom de l'Actif"))
    acquisition_date = models.DateField(verbose_name=_("Date d'Acquisition"))
    initial_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Valeur Initiale"))
    current_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='GOOD', verbose_name=_("État Actuel"))
    location = models.CharField(max_length=100, null=True, blank=True, verbose_name=_("Localisation"))
    
    # L'intégration OHADA lie l'actif à un compte d'immobilisation
    asset_account = models.ForeignKey(
        Account, 
        on_delete=models.PROTECT, 
        limit_choices_to={'number__startswith': '2'}, # Compte d'Immobilisations (Classe 2)
        related_name='assets',
        verbose_name=_("Compte d'Immobilisation (OHADA)")
    )
    
    class Meta:
        verbose_name = _("Actif / Équipement")
        verbose_name_plural = _("Actifs / Équipements")
        
    def __str__(self):
        return self.name