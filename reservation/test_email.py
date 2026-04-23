#!/usr/bin/env python3
"""
Test de la fonctionnalité email pour La Nuit au Zénith
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from app import send_reservation_email
    print("✅ Import de la fonction email réussi")
except ImportError as e:
    print(f"❌ Erreur d'import : {e}")
    sys.exit(1)

try:
    import config
    print("✅ Import de la configuration réussi")

    # Vérifier que les paramètres sont configurés
    if config.MAIL_USERNAME == 'votre-email@gmail.com':
        print("⚠️  ATTENTION : L'email n'est pas configuré dans config.py")
        print("   Veuillez suivre les instructions dans README.md")
    else:
        print("✅ Email configuré dans config.py")

    if config.MAIL_PASSWORD == 'votre-mot-de-passe':
        print("⚠️  ATTENTION : Le mot de passe n'est pas configuré dans config.py")
        print("   Veuillez suivre les instructions dans README.md")
    else:
        print("✅ Mot de passe configuré dans config.py")

except ImportError:
    print("❌ Impossible d'importer config.py")
    sys.exit(1)

print("\n📧 Test de la fonctionnalité email terminé")
print("🔗 Application accessible sur : http://127.0.0.1:5000")
print("📖 Consultez README.md pour la configuration complète")