from rest_framework.routers import DefaultRouter
from .views import (
    AccountViewSet, JournalEntryViewSet, TransactionViewSet, FeeViewSet, 
    PaymentViewSet, ExpenseCategoryViewSet, BudgetViewSet, FundRequestViewSet, 
    ExpenseViewSet, AssetViewSet
)

router = DefaultRouter()

# Comptabilité
router.register(r'accounts', AccountViewSet, basename='account')
router.register(r'journal-entries', JournalEntryViewSet, basename='journal-entry')
router.register(r'transactions', TransactionViewSet, basename='transaction')

# Recettes/Paiements
router.register(r'fees', FeeViewSet, basename='fee')
router.register(r'payments', PaymentViewSet, basename='payment')

# Dépenses/Budget
router.register(r'expense-categories', ExpenseCategoryViewSet, basename='expense-category')
router.register(r'budgets', BudgetViewSet, basename='budget')
router.register(r'fund-requests', FundRequestViewSet, basename='fund-request')
router.register(r'expenses', ExpenseViewSet, basename='expense')

# Actifs/Inventaire
router.register(r'assets', AssetViewSet, basename='asset')

urlpatterns = router.urls