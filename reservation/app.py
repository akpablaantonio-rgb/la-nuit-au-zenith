"""
La Nuit au Zénith - Application Flask
Soirée classique et élégante avec système de réservation
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List
from flask_mail import Mail, Message
import config

app = Flask(__name__)

# Configuration Flask-Mail
app.config['MAIL_SERVER'] = config.MAIL_SERVER
app.config['MAIL_PORT'] = config.MAIL_PORT
app.config['MAIL_USE_TLS'] = config.MAIL_USE_TLS
app.config['MAIL_USE_SSL'] = config.MAIL_USE_SSL
app.config['MAIL_USERNAME'] = config.MAIL_USERNAME
app.config['MAIL_PASSWORD'] = config.MAIL_PASSWORD
app.config['MAIL_DEFAULT_SENDER'] = config.MAIL_DEFAULT_SENDER

# Initialiser Flask-Mail
mail = Mail(app)

# Configuration
RESERVATIONS_FILE = Path('reservations.json')
INITIAL_SPOTS = 70


class ReservationManager:
    """Gère les réservations et les places disponibles"""
    
    def __init__(self, filepath: Path):
        self.filepath = filepath
        self._ensure_file_exists()
    
    def _ensure_file_exists(self) -> None:
        """Crée le fichier de réservations s'il n'existe pas"""
        if not self.filepath.exists():
            initial_data = {
                'spots_remaining': INITIAL_SPOTS,
                'reservations': []
            }
            self._save_data(initial_data)
    
    def _load_data(self) -> Dict:
        """Charge les données de réservations"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {'spots_remaining': INITIAL_SPOTS, 'reservations': []}
    
    def _save_data(self, data: Dict) -> None:
        """Sauvegarde les données de réservations"""
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_spots_remaining(self) -> int:
        """Retourne le nombre de places restantes"""
        data = self._load_data()
        return data.get('spots_remaining', INITIAL_SPOTS)
    
    def add_reservation(self, name: str, phone: str) -> bool:
        """Ajoute une nouvelle réservation"""
        data = self._load_data()
        
        if data['spots_remaining'] <= 0:
            return False
        
        reservation = {
            'id': len(data['reservations']) + 1,
            'name': name.strip(),
            'phone': phone.strip(),
            'date': datetime.now().isoformat()
        }
        
        data['reservations'].append(reservation)
        data['spots_remaining'] -= 1
        self._save_data(data)
        return True
    
    def get_all_reservations(self) -> List[Dict]:
        """Retourne toutes les réservations"""
        data = self._load_data()
        return data.get('reservations', [])
    
    def reset_reservations(self) -> None:
        """Réinitialise toutes les réservations"""
        initial_data = {
            'spots_remaining': INITIAL_SPOTS,
            'reservations': []
        }
        self._save_data(initial_data)


def send_reservation_email(name: str, phone: str, reservation_id: int, spots_remaining: int) -> bool:
    """Envoie un email de confirmation de réservation"""
    try:
        subject = f"Nouvelle réservation - La Nuit au Zénith (#{reservation_id})"

        body = f"""
Nouvelle réservation reçue pour La Nuit au Zénith !

Détails de la réservation :
- Numéro de réservation : #{reservation_id}
- Nom : {name}
- Téléphone : {phone}
- Date de réservation : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
- Places restantes : {spots_remaining}

Cordialement,
Système de réservation La Nuit au Zénith
"""

        msg = Message(subject, recipients=[config.ADMIN_EMAIL])
        msg.body = body

        mail.send(msg)
        return True
    except Exception as e:
        print(f"Erreur lors de l'envoi de l'email : {e}")
        return False


# Initialiser le gestionnaire de réservations
reservation_manager = ReservationManager(RESERVATIONS_FILE)


@app.route('/')
def index():
    """Page d'accueil avec formulaire de réservation"""
    spots = reservation_manager.get_spots_remaining()
    is_full = spots <= 0
    return render_template('index.html', spots=spots, is_full=is_full)


@app.route('/reserve', methods=['POST'])
def reserve():
    """Traite une nouvelle réservation"""
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    
    if not name or not phone:
        return redirect(url_for('index'))
    
    if reservation_manager.add_reservation(name, phone):
        # Récupérer les informations de la dernière réservation
        reservations = reservation_manager.get_all_reservations()
        last_reservation = reservations[-1] if reservations else None
        
        if last_reservation:
            spots_remaining = reservation_manager.get_spots_remaining()
            # Envoyer l'email de confirmation
            send_reservation_email(
                name=last_reservation['name'],
                phone=last_reservation['phone'],
                reservation_id=last_reservation['id'],
                spots_remaining=spots_remaining
            )
        
        return redirect(url_for('welcome'))
    
    return redirect(url_for('index'))


@app.route('/welcome')
def welcome():
    """Page de bienvenue après réservation"""
    return render_template('welcome.html')


@app.route('/menu')
def menu():
    """Page du menu"""
    return render_template('menu.html')


@app.route('/api/spots', methods=['GET'])
def api_get_spots():
    """API pour récupérer les places restantes"""
    spots = reservation_manager.get_spots_remaining()
    return jsonify({'spots': spots})


@app.route('/admin/reset', methods=['POST'])
def admin_reset():
    """Route admin pour réinitialiser les réservations (DEV ONLY)"""
    reservation_manager.reset_reservations()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
