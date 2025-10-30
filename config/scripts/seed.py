import random
from decimal import Decimal
from django.db import transaction

# --- 1. Importation des Modèles (Doit correspondre à votre structure) ---
# NOTE: Le modèle 'User' est assumé être dans 'core.models'
try:
    from core.models import Institution, AcademicYear, User
except ImportError:
    print("ATTENTION: Les modèles 'core' sont nécessaires.")
    # On définit des stubs pour que le script puisse être lu/adapté, 
    # mais vous devez avoir vos vrais modèles ici.
    class User: pass
    class Institution: pass
    class AcademicYear: pass

# Academics
from academics.models import (
    Option, Class, Domain, Course, Category, Semester, Assessment, Weight
)
# Students
from students.models import Parent, Student, Enrollment
# Evaluation
from evaluation.models import Grade, Result, Conduct, ResitExam
# Teaching
from teaching.models import CourseAssignment, TimeSlotDistribution
# Finance
from finance.models import (
    Account, JournalEntry, Transaction, Fee, Payment, 
    ExpenseCategory, Budget, FundRequest, Expense, Asset
)


# --- 2. Variables Globales de Données Simples ---

YEARS = ['2023-2024', '2024-2025']
ROLES = [('ADMIN', 'Administrateur'), ('ENSEIGNANT', 'Enseignant'), ('CAISSIER', 'Caissier'), ('SECRETAIRE', 'Secrétaire')]

# --- 3. Fonction de Nettoyage ---

@transaction.atomic
def cleanup_data():
    """ Supprime toutes les données existantes dans l'ordre inverse des dépendances. """
    print("--- Nettoyage des données existantes ---")
    
    # Nettoyage Evaluation & Teaching (dépendent des FK)
    ResitExam.objects.all().delete()
    Grade.objects.all().delete()
    Result.objects.all().delete()
    Conduct.objects.all().delete()
    TimeSlotDistribution.objects.all().delete()
    
    # Nettoyage Finance (dépendent des FK)
    Payment.objects.all().delete()
    Expense.objects.all().delete()
    FundRequest.objects.all().delete()
    Budget.objects.all().delete()
    Asset.objects.all().delete()
    Transaction.objects.all().delete()
    JournalEntry.objects.all().delete()
    Fee.objects.all().delete()
    ExpenseCategory.objects.all().delete()
    
    # Nettoyage Students, Academics, Teaching (dépendent des FK)
    Enrollment.objects.all().delete()
    Student.objects.all().delete()
    Parent.objects.all().delete()
    CourseAssignment.objects.all().delete()
    Weight.objects.all().delete()
    Assessment.objects.all().delete()
    Semester.objects.all().delete()
    Category.objects.all().delete()
    Course.objects.all().delete()
    Domain.objects.all().delete()
    Class.objects.all().delete()
    Option.objects.all().delete()
    
    # Nettoyage Finance & Core (Base)
    Account.objects.all().delete()
    
    # Nettoyage Core
    User.objects.all().delete()
    AcademicYear.objects.all().delete()
    Institution.objects.all().delete()
    
    print("Nettoyage terminé.")


# --- 4. Fonctions de Création par Application ---

def create_core_data():
    print("Création des données CORE...")
    
    # Institution
    inst = Institution.objects.create(designation="Complexe Scolaire La Promesse")
    
    # Academic Years
    year_24 = AcademicYear.objects.create(libelle=YEARS[0])
    year_25 = AcademicYear.objects.create(libelle=YEARS[1])
    
    # Users
    users = []
    users.append(User.objects.create(noms="Admin General", email="admin@promesse.cd", user_role="ADMIN"))
    users.append(User.objects.create(noms="Professeur MUKUNDA", email="mukunda@promesse.cd", user_role="ENSEIGNANT"))
    users.append(User.objects.create(noms="Professeur KABULO", email="kabulo@promesse.cd", user_role="ENSEIGNANT"))
    users.append(User.objects.create(noms="Mme. NTUMBA (Caissière)", email="caisse@promesse.cd", user_role="CAISSIER"))
    users.append(User.objects.create(noms="M. KABEYA (Secrétaire)", email="secretaire@promesse.cd", user_role="SECRETAIRE"))
    
    return inst, year_24, year_25, users

def create_finance_data(year_24):
    print("Création des données FINANCE...")

    # Comptes OHADA
    acc_caisse = Account.objects.create(number='571', title='Caisse')
    acc_banque = Account.objects.create(number='521', title='Banque')
    acc_vente = Account.objects.create(number='701', title='Vente Marchandises/Frais')
    acc_charge_pers = Account.objects.create(number='650', title='Charges du Personnel')
    acc_immob_corp = Account.objects.create(number='230', title='Immobilisations Corporelles')
    
    # Catégories de Dépenses
    cat_mat = ExpenseCategory.objects.create(designation='Matériel Didactique', expense_account=acc_charge_pers)
    cat_rep = ExpenseCategory.objects.create(designation='Réparation et Maintenance', expense_account=acc_charge_pers)
    
    # Frais Scolaires
    fee_scol = Fee.objects.create(
        designation="Frais Scolarité (Plein)", 
        amount=Decimal('500.00'), 
        academic_year=year_24, 
        revenue_account=acc_vente
    )
    
    # Actif (à part)
    Asset.objects.create(
        name="Ordinateur Bureau DG",
        acquisition_date='2023-08-15',
        initial_value=Decimal('1200.00'),
        location="Bureau DG",
        asset_account=acc_immob_corp
    )

    return acc_caisse, acc_vente, fee_scol, cat_mat

def create_academics_data():
    print("Création des données ACADEMICS...")
    
    # Options
    opt_comm = Option.objects.create(designation='Commerciale', type_option='Technique')
    opt_litt = Option.objects.create(designation='Littéraire', type_option='Humanitaire')
    
    # Domains & Courses
    dom_science = Domain.objects.create(designation='Sciences Exactes')
    dom_soc = Domain.objects.create(designation='Sciences Sociales')
    
    crs_math = Course.objects.create(designation='Mathématiques', domain=dom_science)
    crs_phys = Course.objects.create(designation='Physique', domain=dom_science)
    crs_fr = Course.objects.create(designation='Français', domain=dom_soc)
    crs_hg = Course.objects.create(designation='Histoire/Géographie', domain=dom_soc)
    
    # Classes
    cl_4com = Class.objects.create(designation='4e', option=opt_comm, titulaire=User.objects.filter(user_role='ENSEIGNANT')[0])
    cl_5lit = Class.objects.create(designation='5e', option=opt_litt, titulaire=User.objects.filter(user_role='ENSEIGNANT')[1])
    
    # Evaluation Structure
    cat_per = Category.objects.create(designation='Période')
    cat_exam = Category.objects.create(designation='Examen')
    
    sem_1 = Semester.objects.create(intitule='1er Semestre')
    
    ass_p1 = Assessment.objects.create(intitule='1ère Période', category=cat_per, semester=sem_1, actif=True)
    ass_exam1 = Assessment.objects.create(intitule='Examen Semestre 1', category=cat_exam, semester=sem_1, actif=False)
    
    # Weights (Pondération)
    Weight.objects.create(max_score=20, class_obj=cl_4com, course=crs_math, category=cat_per)
    Weight.objects.create(max_score=50, class_obj=cl_4com, course=crs_math, category=cat_exam)
    Weight.objects.create(max_score=10, class_obj=cl_4com, course=crs_fr, category=cat_per)
    
    return cl_4com, crs_math, crs_fr, ass_p1, ass_exam1

def create_teaching_data(cl_4com, crs_math, crs_fr, year_24):
    print("Création des données TEACHING...")
    teacher_math = User.objects.get(noms="Professeur MUKUNDA")
    teacher_fr = User.objects.get(noms="Professeur KABULO")

    # Affectation Maths
    ass_math = CourseAssignment.objects.create(
        teacher=teacher_math, 
        course=crs_math, 
        classe=cl_4com, 
        academic_year=year_24,
        is_main_teacher=True
    )
    # Distribution Horaire Maths
    TimeSlotDistribution.objects.create(assignment=ass_math, hours_per_week=4, coefficient=5)
    
    # Affectation Français
    ass_fr = CourseAssignment.objects.create(
        teacher=teacher_fr, 
        course=crs_fr, 
        classe=cl_4com, 
        academic_year=year_24,
        is_main_teacher=True
    )
    # Distribution Horaire Français
    TimeSlotDistribution.objects.create(assignment=ass_fr, hours_per_week=2, coefficient=3)
    
    return ass_math, ass_fr

def create_students_data(cl_4com, year_24):
    print("Création des données STUDENTS...")
    
    # Parents
    parent_1 = Parent.objects.create(noms="BETO MULUMBA", telephone="0970000001", genre='M')
    parent_2 = Parent.objects.create(noms="KAZADI MWAMBA", telephone="0970000002", genre='F')
    
    # Students
    student_1 = Student.objects.create(
        noms="BETO John", 
        matricule="24LA001", 
        date_naissance='2008-01-15', 
        genre='M', 
        institution=Institution.objects.first(), 
        parent_principal=parent_1
    )
    student_2 = Student.objects.create(
        noms="KAZADI Marie", 
        matricule="24LA002", 
        date_naissance='2009-03-22', 
        genre='F', 
        institution=Institution.objects.first(), 
        parent_principal=parent_2
    )
    
    # Enrollments
    Enrollment.objects.create(student=student_1, classe=cl_4com, academic_year=year_24)
    Enrollment.objects.create(student=student_2, classe=cl_4com, academic_year=year_24)

    return student_1, student_2, parent_1

def create_payment_and_transaction(student, fee, acc_caisse, acc_vente, cashier, year_24):
    """ Crée une transaction et un paiement associé """
    amount = fee.amount # Paiement complet
    
    # 1. Création de la Transaction
    transaction = Transaction.objects.create(
        transaction_type='REC',
        description=f"Paiement Frais Scolarité {fee.designation} par {student.noms}",
        recorded_by=cashier
    )
    
    # 2. Création des Écritures (Débit/Crédit)
    # Débit: Compte Caisse (571)
    JournalEntry.objects.create(
        account=acc_caisse, 
        amount=amount, 
        entry_type='D', 
        transaction=transaction
    )
    # Crédit: Compte de Produits (701)
    JournalEntry.objects.create(
        account=acc_vente, 
        amount=amount, 
        entry_type='C', 
        transaction=transaction
    )
    
    # 3. Création du Paiement
    payment = Payment.objects.create(
        student=student,
        fee=fee,
        amount_paid=amount,
        reference_number=f"REC-{transaction.id}",
        collector=cashier,
        transaction=transaction
    )
    return payment

def create_evaluation_data(student_1, student_2, cl_4com, crs_math, crs_fr, ass_p1, year_24):
    print("Création des données EVALUATION...")

    # Notes (Grade) pour la 1ère Période (ass_p1)
    # BETO John
    Grade.objects.create(
        course=crs_math, 
        assessment=ass_p1, 
        student=student_1, 
        academic_year=year_24, 
        value=15 # Sur 20 max
    )
    Grade.objects.create(
        course=crs_fr, 
        assessment=ass_p1, 
        student=student_1, 
        academic_year=year_24, 
        value=9 # Sur 10 max
    )
    
    # KAZADI Marie
    Grade.objects.create(
        course=crs_math, 
        assessment=ass_p1, 
        student=student_2, 
        academic_year=year_24, 
        value=18 
    )
    Grade.objects.create(
        course=crs_fr, 
        assessment=ass_p1, 
        student=student_2, 
        academic_year=year_24, 
        value=7 
    )
    
    # Conduite
    Conduct.objects.create(
        student=student_1,
        assessment=ass_p1,
        academic_year=year_24,
        value='TB'
    )
    
    # Résultat (Simplifié, le pourcentage réel nécessiterait un calcul complexe)
    Result.objects.create(
        student=student_1,
        academic_year=year_24,
        assessment_name="1ère Période",
        percentage=Decimal('85.00'),
        decision="Admis",
        place=1
    )


# --- 5. Fonction principale d'exécution ---

def run_seed(*args, **kwargs):
    """ Fonction principale qui exécute toutes les étapes du seeding. """
    try:
        cleanup_data()
        
        with transaction.atomic():
            # 1. CORE
            inst, year_24, year_25, users = create_core_data()
            admin_user = users[0]
            cashier = users[3]

            # 2. FINANCE (Base)
            acc_caisse, acc_vente, fee_scol, cat_mat = create_finance_data(year_24)

            # 3. ACADEMICS
            cl_4com, crs_math, crs_fr, ass_p1, ass_exam1 = create_academics_data()

            # 4. TEACHING
            ass_math, ass_fr = create_teaching_data(cl_4com, crs_math, crs_fr, year_24)

            # 5. STUDENTS
            student_1, student_2, parent_1 = create_students_data(cl_4com, year_24)
            
            # 6. FINANCE (Transactions réelles)
            create_payment_and_transaction(student_1, fee_scol, acc_caisse, acc_vente, cashier, year_24)
            
            # 7. EVALUATION
            create_evaluation_data(student_1, student_2, cl_4com, crs_math, crs_fr, ass_p1, year_24)

        print("\n✅ Seeding terminé avec succès !")
        print("Données créées:")
        print(f" - Utilisateurs: {User.objects.count()}")
        print(f" - Élèves: {Student.objects.count()}")
        print(f" - Affectations de Cours: {CourseAssignment.objects.count()}")
        print(f" - Transactions: {Transaction.objects.count()}")

    except Exception as e:
        print(f"\n❌ ERREUR lors du seeding: {e}")
        raise e

# Si vous exécutez ce script directement (déconseillé en production)
if __name__ == '__main__':
    run_seed()