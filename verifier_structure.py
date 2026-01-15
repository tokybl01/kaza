# verifier_structure.py
"""
Script de vérification de l'intégrité du projet
"""

import os
import sys
import json

def verifier_fichiers_obligatoires():
    """Vérifie les fichiers obligatoires"""
    fichiers = ["app1.py", "database.py", "bulletin_sage_new_generator.py", 
                "config.py", "requirements.txt", "README.md"]
    
    print("📄 Fichiers obligatoires:")
    for fichier in fichiers:
        if os.path.exists(fichier):
            print(f"  ✅ {fichier}")
        else:
            print(f"  ❌ {fichier} - MANQUANT")
            return False
    return True

def creer_dossiers():
    """Crée les dossiers nécessaires"""
    dossiers = ["data", "data/backups", "data/bulletins", "utils", "tests", "docs"]
    
    print("\n📁 Création des dossiers:")
    for dossier in dossiers:
        if not os.path.exists(dossier):
            os.makedirs(dossier, exist_ok=True)
            print(f"  📁 {dossier} créé")
        else:
            print(f"  ✅ {dossier} existe déjà")

def verifier_dependances():
    """Vérifie les dépendances"""
    try:
        import streamlit
        import pandas
        import numpy
        import plotly
        import fpdf2
        
        print("\n🐍 Dépendances Python:")
        print(f"  ✅ streamlit {streamlit.__version__}")
        print(f"  ✅ pandas {pandas.__version__}")
        print(f"  ✅ numpy {numpy.__version__}")
        print(f"  ✅ plotly {plotly.__version__}")
        print(f"  ✅ fpdf2 {fpdf2.__version__}")
        return True
    except ImportError as e:
        print(f"\n❌ Dépendance manquante: {e}")
        print("  Installez avec: pip install -r requirements.txt")
        return False

def verifier_salaries_json():
    """Vérifie le fichier salaries.json"""
    if not os.path.exists("salaries.json"):
        print("\n❌ salaries.json non trouvé")
        print("  Placez votre fichier salaries.json dans ce dossier")
        return False, 0
    
    try:
        with open("salaries.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        nb_salaries = len(data.get("salaries", []))
        association = data.get("association", "Non spécifié")
        
        print(f"\n📋 Fichier salaries.json:")
        print(f"  ✅ Structure valide")
        print(f"  🏢 Association: {association}")
        print(f"  👥 Nombre de salariés: {nb_salaries}")
        
        if nb_salaries > 0:
            premier = data["salaries"][0]
            print(f"  📍 Exemple: {premier.get('prenom', '')} {premier.get('nom', '')}")
        
        return True, nb_salaries
    except json.JSONDecodeError as e:
        print(f"\n❌ Erreur JSON: {e}")
        return False, 0
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        return False, 0

def verifier_base_donnees():
    """Vérifie la base de données"""
    try:
        sys.path.insert(0, os.getcwd())
        from database import Database
        
        db = Database("salaries.db")
        integre, message = db.verifier_integrite()
        
        if integre:
            stats = db.get_statistiques()
            total = stats.get("total_employes", 0)
            
            print(f"\n🗄️ Base de données:")
            print(f"  ✅ {message}")
            print(f"  👥 Employés dans la base: {total}")
            return True, total
        else:
            print(f"\n❌ Base de données: {message}")
            return False, 0
    except ImportError:
        print("\n❌ Impossible d'importer database.py")
        return False, 0
    except Exception as e:
        print(f"\n❌ Erreur base de données: {e}")
        return False, 0

def creer_fichiers_manquants():
    """Crée les fichiers manquants"""
    
    # config.py
    config_content = '''# config.py
APP_NAME = "Système de Gestion des Salaires Mayotte"
APP_VERSION = "1.0.0"
DB_PATH = "salaries.db"
BULLETIN_OUTPUT_DIR = "data/bulletins/"
'''
    
    # README.md
    readme_content = '''# Système de Gestion des Salaires Mayotte

## Installation
pip install -r requirements.txt

## Lancement
streamlit run app1.py
'''
    
    # requirements.txt
    requirements_content = '''streamlit>=1.29.0
pandas>=2.1.4
numpy>=1.24.3
plotly>=5.18.0
fpdf2>=2.7.7
'''
    
    fichiers = {
        "config.py": config_content,
        "README.md": readme_content,
        "requirements.txt": requirements_content
    }
    
    print("\n🛠️ Création des fichiers manquants:")
    for fichier, contenu in fichiers.items():
        if not os.path.exists(fichier):
            with open(fichier, "w", encoding="utf-8") as f:
                f.write(contenu)
            print(f"  📄 {fichier} créé")

def menu_principal():
    """Affiche le menu principal"""
    print("="*60)
    print("🔧 VÉRIFICATEUR DU SYSTÈME DE GESTION DES SALAIRES")
    print("="*60)
    print("1. Vérification complète")
    print("2. Vérifier uniquement les fichiers")
    print("3. Vérifier uniquement les dépendances")
    print("4. Créer les fichiers manquants")
    print("5. Quitter")
    print("="*60)

def verification_complete():
    """Exécute une vérification complète"""
    print("\n" + "="*60)
    print("🔍 VÉRIFICATION COMPLÈTE")
    print("="*60)
    
    # 1. Dossiers
    creer_dossiers()
    
    # 2. Fichiers obligatoires
    fichiers_ok = verifier_fichiers_obligatoires()
    if not fichiers_ok:
        creer_fichiers_manquants()
    
    # 3. Dépendances
    dependances_ok = verifier_dependances()
    
    # 4. Fichier JSON
    json_ok, nb_json = verifier_salaries_json()
    
    # 5. Base de données
    bd_ok, nb_bd = verifier_base_donnees()
    
    # Résumé
    print("\n" + "="*60)
    print("📊 RÉSUMÉ")
    print("="*60)
    
    if fichiers_ok and dependances_ok and json_ok:
        print("✅ Système prêt à fonctionner")
        
        if nb_json > 0 and nb_bd == 0:
            print("\n💡 CONSEIL: Vous avez des salariés dans le JSON mais pas dans la base.")
            print("   Importez-les depuis l'interface Streamlit ou avec:")
            print("   python -c \"from database import Database; db = Database(); db.importer_depuis_json('salaries.json')\"")
    else:
        print("⚠️  Des problèmes ont été détectés")
    
    print(f"\n📁 Répertoire: {os.getcwd()}")
    print("🚀 Pour démarrer: streamlit run app1.py")

def main():
    """Fonction principale"""
    while True:
        menu_principal()
        choix = input("\n👉 Votre choix (1-5): ").strip()
        
        if choix == "1":
            verification_complete()
        elif choix == "2":
            verifier_fichiers_obligatoires()
        elif choix == "3":
            verifier_dependances()
        elif choix == "4":
            creer_fichiers_manquants()
        elif choix == "5":
            print("\n👋 Au revoir!")
            break
        else:
            print("\n❌ Choix invalide!")
        
        if choix != "5":
            input("\n↵ Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    main()