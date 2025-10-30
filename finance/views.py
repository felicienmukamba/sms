from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import (
    Account, JournalEntry, Transaction, Fee, Payment, 
    ExpenseCategory, Budget, FundRequest, Expense, Asset
)
from .serializers import (
    AccountSerializer, JournalEntrySerializer, TransactionSerializer, FeeSerializer, 
    PaymentSerializer, ExpenseCategorySerializer, BudgetSerializer, 
    FundRequestSerializer, ExpenseSerializer, AssetSerializer
)

# --- ViewSets pour la Comptabilité (OHADA) ---

class AccountViewSet(viewsets.ModelViewSet):
    """ API pour le Plan Comptable Général. """
    queryset = Account.objects.all().order_by('number')
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['number', 'title']

class JournalEntryViewSet(viewsets.ModelViewSet):
    """ API pour les écritures de journal (généralement en lecture seule ou gérées via Transaction). """
    # Inclure la transaction pour des requêtes optimisées
    queryset = JournalEntry.objects.all().select_related('account', 'transaction').order_by('transaction__date')
    serializer_class = JournalEntrySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['account', 'entry_type', 'transaction']

class TransactionViewSet(viewsets.ModelViewSet):
    """ API pour les transactions complètes (Débit/Crédit). """
    queryset = Transaction.objects.all().prefetch_related('entries').select_related('recorded_by').order_by('-date')
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['transaction_type', 'recorded_by']
    # La méthode create est surchargée dans le serializer pour gérer les entries.

# --- ViewSets pour les Recettes et Paiements ---

class FeeViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des Frais Scolaires. """
    queryset = Fee.objects.all().select_related('academic_year', 'revenue_account').order_by('academic_year', 'designation')
    serializer_class = FeeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['academic_year', 'revenue_account']

class PaymentViewSet(viewsets.ModelViewSet):
    """ API pour l'enregistrement des paiements (Recettes). """
    queryset = Payment.objects.all().select_related('student', 'fee', 'collector', 'transaction').order_by('-date')
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'fee', 'collector', 'date']

# --- ViewSets pour les Dépenses et le Budget ---

class ExpenseCategoryViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des Catégories de Dépenses. """
    queryset = ExpenseCategory.objects.all().select_related('expense_account')
    serializer_class = ExpenseCategorySerializer
    permission_classes = [IsAuthenticated]

class BudgetViewSet(viewsets.ModelViewSet):
    """ API pour la gestion du Budget. """
    queryset = Budget.objects.all().select_related('category', 'academic_year').order_by('academic_year', 'category')
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['academic_year', 'category']

class FundRequestViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des Demandes de Fonds. """
    queryset = FundRequest.objects.all().select_related('requester', 'category', 'approved_by').order_by('-date_requested')
    serializer_class = FundRequestSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'requester', 'category']

class ExpenseViewSet(viewsets.ModelViewSet):
    """ API pour l'enregistrement des dépenses (Décaissements). """
    queryset = Expense.objects.all().select_related('category', 'disburser', 'fund_request', 'transaction').order_by('-date')
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type', 'category', 'disburser', 'date']

# --- ViewSets pour les Actifs ---

class AssetViewSet(viewsets.ModelViewSet):
    """ API pour la gestion des Actifs / Inventaire. """
    queryset = Asset.objects.all().select_related('asset_account').order_by('name')
    serializer_class = AssetSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['current_status', 'location', 'asset_account']