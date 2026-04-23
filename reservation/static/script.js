/**
 * La Nuit au Zénith - Script Principal
 * Gère les animations, interactions et scroll reveal
 */

class NuitZenithApp {
    constructor() {
        this.init();
        this.setupScrollReveal();
        this.setupFormValidation();
    }

    /**
     * Initialise l'application
     */
    init() {
        console.log('🌙 La Nuit au Zénith - Application initalisée');
        this.setupScrollReveal();
    }

    /**
     * Scroll Reveal - Anime les éléments au scroll
     */
    setupScrollReveal() {
        const reveals = document.querySelectorAll('.scroll-reveal');

        if (!reveals.length) return;

        const observerOptions = {
            threshold: 0.15,
            rootMargin: '0px 0px -100px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    // Animation staggered
                    entry.target.style.animation = 'fadeIn 0.8s ease-out forwards';
                }
            });
        }, observerOptions);

        reveals.forEach((reveal, index) => {
            observer.observe(reveal);
            // Délai entre chaque animation
            reveal.style.animationDelay = `${index * 0.1}s`;
        });
    }

    /**
     * Validation du formulaire avant soumission
     */
    setupFormValidation() {
        const form = document.getElementById('reservationForm');
        
        if (!form) return;

        form.addEventListener('submit', (e) => {
            const name = document.getElementById('name');
            const phone = document.getElementById('phone');

            // Validation simple
            if (!name.value.trim()) {
                e.preventDefault();
                this.showError('Veuillez entrer votre nom complet');
                return;
            }

            if (!phone.value.trim() || phone.value.trim().length < 8) {
                e.preventDefault();
                this.showError('Veuillez entrer un numéro de téléphone valide');
                return;
            }

            // Success animation
            this.showSuccess('Réservation en cours...');
        });
    }

    /**
     * Affiche un message d'erreur
     */
    showError(message) {
        this.showNotification(message, 'error');
    }

    /**
     * Affiche un message de succès
     */
    showSuccess(message) {
        this.showNotification(message, 'success');
    }

    /**
     * Notification générique
     */
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 25px;
            background: ${type === 'error' ? '#d32f2f' : '#25D366'};
            color: white;
            border-radius: 8px;
            font-weight: 600;
            z-index: 10000;
            animation: slideIn 0.3s ease-out;
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        `;

        document.body.appendChild(notification);

        // Style pour l'animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from {
                    transform: translateX(400px);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
        `;
        document.head.appendChild(style);

        // Supprimer après 3 secondes
        setTimeout(() => {
            notification.style.animation = 'slideIn 0.3s ease-out reverse';
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    }

    /**
     * Parallax effect sur les cercles (optionnel)
     */
    setupParallax() {
        document.addEventListener('mousemove', (e) => {
            const circles = document.querySelectorAll('.circle');
            const x = e.clientX / window.innerWidth;
            const y = e.clientY / window.innerHeight;

            circles.forEach((circle, index) => {
                const speed = (index + 1) * 10;
                circle.style.transform = `translate(${x * speed}px, ${y * speed}px)`;
            });
        });
    }
}

// Initialiser l'app au chargement du DOM
document.addEventListener('DOMContentLoaded', () => {
    new NuitZenithApp();

    // Animation des input au focus
    const inputs = document.querySelectorAll('.form-input');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.style.animation = 'pulse 0.4s ease-out';
        });
    });

    // Ajouter l'animation pulse au CSS
    const style = document.createElement('style');
    style.textContent = `
        @keyframes pulse {
            0% { transform: translateY(0); }
            50% { transform: translateY(-3px); }
            100% { transform: translateY(0); }
        }
    `;
    document.head.appendChild(style);
});

// Log pour le debug en développement
if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
    console.log('🎭 Mode développement activé');
}