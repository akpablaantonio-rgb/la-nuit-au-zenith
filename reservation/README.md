# La Nuit au Zénith - Configuration Email

## Configuration de l'envoi d'emails

Pour recevoir les notifications de réservation par email, vous devez configurer votre compte Gmail :

### 1. Activer la vérification en deux étapes
1. Allez sur votre compte Google
2. Paramètres de sécurité > Vérification en deux étapes
3. Activez la vérification en deux étapes

### 2. Générer un mot de passe d'application
1. Dans les paramètres de sécurité Google
2. "Mots de passe d'application"
3. Sélectionnez "Autre" et nommez-le "La Nuit au Zénith"
4. Copiez le mot de passe généré (16 caractères)

### 3. Configurer le fichier config.py
Remplacez les valeurs dans `config.py` :

```python
MAIL_USERNAME = 'votre-email@gmail.com'  # Votre email Gmail
MAIL_PASSWORD = 'xxxx xxxx xxxx xxxx'     # Le mot de passe d'application généré
ADMIN_EMAIL = 'votre-email@gmail.com'     # Email où recevoir les réservations
```

### 4. Lancer l'application
```bash
python app.py
```

### Format de l'email de réservation
Chaque nouvelle réservation génère un email avec :
- Numéro de réservation unique
- Nom du client
- Numéro de téléphone
- Date et heure de la réservation
- Nombre de places restantes

## Sécurité
- Le mot de passe d'application est spécifique à cette application
- Il peut être révoqué à tout moment depuis les paramètres Google
- Les informations sensibles ne sont pas stockées en clair