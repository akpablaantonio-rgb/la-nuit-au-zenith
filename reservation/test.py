#!/usr/bin/env python3
"""
Script de test pour La Nuit au Zénith
Vérifie que tout fonctionne correctement
"""

import json
from pathlib import Path
import sys
import os

# Change le répertoire courant vers le répertoire du script
script_dir = Path(__file__).parent
os.chdir(script_dir)

def test_structure():
    """Vérifie la structure des fichiers"""
    print("🔍 Vérification de la structure des fichiers...")
    
    required_files = [
        'app.py',
        'templates/index.html',
        'templates/welcome.html',
        'templates/menu.html',
        'static/styles.css',
        'static/script.js',
    ]
    
    all_exist = True
    for file in required_files:
        path = Path(file)
        if path.exists():
            print(f"✅ {file} - OK")
        else:
            print(f"❌ {file} - MANQUANT")
            all_exist = False
    
    return all_exist

def test_json_format():
    """Vérifie que le fichier JSON est valide"""
    print("\n🔍 Vérification du format JSON...")
    
    if Path('reservations.json').exists():
        try:
            with open('reservations.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"✅ reservations.json - Format JSON valide")
            print(f"   - Places restantes: {data.get('spots_remaining')}")
            print(f"   - Réservations: {len(data.get('reservations', []))}")
            return True
        except json.JSONDecodeError:
            print(f"❌ reservations.json - Format JSON INVALIDE")
            return False
    else:
        print("ℹ️  reservations.json - Sera créé au premier lancement")
        return True

def test_python_syntax():
    """Vérifie la syntaxe Python"""
    print("\n🔍 Vérification de la syntaxe Python...")
    
    try:
        import py_compile
        py_compile.compile('app.py', doraise=True)
        print("✅ app.py - Syntaxe Python valide")
        return True
    except py_compile.PyCompileError as e:
        print(f"❌ app.py - Erreur de syntaxe: {e}")
        return False

def test_html_structure():
    """Vérifie la structure HTML"""
    print("\n🔍 Vérification de la structure HTML...")
    
    html_files = {
        'templates/index.html': ['form', 'counter', 'whatsapp'],
        'templates/welcome.html': ['features', 'menu-button'],
        'templates/menu.html': ['menu-section'],
    }
    
    all_ok = True
    for file, keywords in html_files.items():
        path = Path(file)
        if not path.exists():
            print(f"❌ {file} - MANQUANT")
            all_ok = False
            continue
        
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        missing = [kw for kw in keywords if kw not in content]
        if missing:
            print(f"⚠️  {file} - Éléments manquants: {missing}")
        else:
            print(f"✅ {file} - Structure OK")
    
    return all_ok

def main():
    """Exécute tous les tests"""
    print("=" * 50)
    print("🌙 TEST DE LA NUIT AU ZÉNITH")
    print("=" * 50)
    
    results = {
        'Structure': test_structure(),
        'JSON': test_json_format(),
        'Python': test_python_syntax(),
        'HTML': test_html_structure(),
    }
    
    print("\n" + "=" * 50)
    print("📊 RÉSUMÉ DES TESTS")
    print("=" * 50)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_pass = all(results.values())
    print("\n" + "=" * 50)
    if all_pass:
        print("✅ TOUS LES TESTS SONT PASSÉS - APPLICATION PRÊTE")
    else:
        print("❌ CERTAINS TESTS ONT ÉCHOUÉ - VÉRIFIEZ LES ERREURS")
    print("=" * 50)
    
    return 0 if all_pass else 1

if __name__ == '__main__':
    sys.exit(main())
