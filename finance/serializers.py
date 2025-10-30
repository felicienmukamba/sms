from rest_framework import serializers
from .models import (
    Account, JournalEntry, Transaction, Fee, Payment, 
    ExpenseCategory, Budget, FundRequest, Expense, Asset
)

# --- 1. Comptes et Écritures (Niveau Comptable) ---

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = '__all__'
        read_only_fields = ('id',)

class JournalEntrySerializer(serializers.ModelSerializer):
    account_number = serializers.CharField(source='account.number', read_only=True)
    account_title = serializers.CharField(source='account.title', read_only=True)
    entry_type_display = serializers.CharField(source='get_entry_type_display', read_only=True)
    
    class Meta:
        model = JournalEntry
        # transaction doit être omis lors de la création d'une transaction, 
        # car il sera géré par le TransactionSerializer
        fields = [
            'id', 'account', 'account_number', 'account_title', 
            'amount', 'entry_type', 'entry_type_display', 'transaction' 
        ]
        read_only_fields = ('id', 'account_number', 'account_title', 'entry_type_display', 'transaction')

class TransactionSerializer(serializers.ModelSerializer):
    # Les écritures du journal sont imbriquées dans la transaction
    entries = JournalEntrySerializer(many=True)
    recorded_by_noms = serializers.CharField(source='recorded_by.noms', read_only=True)
    transaction_type_display = serializers.CharField(source='get_transaction_type_display', read_only=True)

    class Meta:
        model = Transaction
        fields = [
            'id', 'date', 'transaction_type', 'transaction_type_display', 
            'description', 'recorded_by', 'recorded_by_noms', 'entries'
        ]
        read_only_fields = ('id', 'date', 'recorded_by_noms', 'transaction_type_display')
        
    def create(self, validated_data):
        # Récupère les écritures de journal avant de créer la transaction
        entries_data = validated_data.pop('entries')
        
        # 1. Création de la Transaction
        transaction = Transaction.objects.create(**validated_data)
        
        # 2. Création des JournalEntry et vérification de l'équilibre (Débit = Crédit)
        total_debit = 0
        total_credit = 0
        
        for entry_data in entries_data:
            entry_type = entry_data.get('entry_type')
            amount = entry_data.get('amount')
            
            if entry_type == JournalEntry.DEBIT:
                total_debit += amount
            elif entry_type == JournalEntry.CREDIT:
                total_credit += amount
                
            JournalEntry.objects.create(transaction=transaction, **entry_data)

        # Vérification de l'équilibre
        if total_debit != total_credit:
            # Si déséquilibré, annuler la transaction (ou logguer l'erreur)
            transaction.delete()
            raise serializers.ValidationError(
                _("La transaction doit être équilibrée. Débit total (%(debit)s) != Crédit total (%(credit)s).") % {
                    'debit': total_debit, 'credit': total_credit
                }
            )

        return transaction

# --- 2. Recettes et Paiements ---

class FeeSerializer(serializers.ModelSerializer):
    revenue_account_number = serializers.CharField(source='revenue_account.number', read_only=True)
    
    class Meta:
        model = Fee
        fields = '__all__'
        read_only_fields = ('id', 'revenue_account_number')

class PaymentSerializer(serializers.ModelSerializer):
    student_noms = serializers.CharField(source='student.noms', read_only=True)
    fee_designation = serializers.CharField(source='fee.designation', read_only=True)
    collector_noms = serializers.CharField(source='collector.noms', read_only=True)
    transaction_id = serializers.IntegerField(source='transaction.id', read_only=True) # ID de la transaction liée
    
    class Meta:
        model = Payment
        fields = [
            'id', 'student', 'student_noms', 'fee', 'fee_designation', 
            'amount_paid', 'date', 'reference_number', 'collector', 
            'collector_noms', 'transaction', 'transaction_id'
        ]
        read_only_fields = ('id', 'date', 'student_noms', 'fee_designation', 'collector_noms', 'transaction_id')

# --- 3. Dépenses, Budget et Demandes de Fonds ---

class ExpenseCategorySerializer(serializers.ModelSerializer):
    expense_account_number = serializers.CharField(source='expense_account.number', read_only=True)
    
    class Meta:
        model = ExpenseCategory
        fields = '__all__'
        read_only_fields = ('id', 'expense_account_number')

class BudgetSerializer(serializers.ModelSerializer):
    category_designation = serializers.CharField(source='category.designation', read_only=True)
    academic_year_libelle = serializers.CharField(source='academic_year.libelle', read_only=True)

    class Meta:
        model = Budget
        fields = '__all__'
        read_only_fields = ('id', 'category_designation', 'academic_year_libelle')

class FundRequestSerializer(serializers.ModelSerializer):
    requester_noms = serializers.CharField(source='requester.noms', read_only=True)
    category_designation = serializers.CharField(source='category.designation', read_only=True)
    approved_by_noms = serializers.CharField(source='approved_by.noms', read_only=True)
    
    class Meta:
        model = FundRequest
        fields = '__all__'
        read_only_fields = ('id', 'date_requested', 'requester_noms', 'category_designation', 'approved_by_noms')

class ExpenseSerializer(serializers.ModelSerializer):
    category_designation = serializers.CharField(source='category.designation', read_only=True)
    disburser_noms = serializers.CharField(source='disburser.noms', read_only=True)
    fund_request_id = serializers.IntegerField(source='fund_request.id', read_only=True)
    transaction_id = serializers.IntegerField(source='transaction.id', read_only=True)

    class Meta:
        model = Expense
        fields = [
            'id', 'type', 'amount_paid', 'date', 'description', 
            'fund_request', 'fund_request_id', 'category', 'category_designation', 
            'disburser', 'disburser_noms', 'transaction', 'transaction_id'
        ]
        read_only_fields = ('id', 'date', 'category_designation', 'disburser_noms', 'fund_request_id', 'transaction_id')

# --- 4. Actifs ---

class AssetSerializer(serializers.ModelSerializer):
    asset_account_number = serializers.CharField(source='asset_account.number', read_only=True)
    
    class Meta:
        model = Asset
        fields = '__all__'
        read_only_fields = ('id', 'asset_account_number')