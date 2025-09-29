from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
import base64
import cv2
import numpy as np
from datetime import datetime
import json
from ml_model import asl_predictor

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///asl_learning.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    language = db.Column(db.String(10), default='en')
    theme = db.Column(db.String(10), default='light')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class QuizScore(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    total_questions = db.Column(db.Integer, nullable=False)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)

# ASL Alphabet data
ASL_ALPHABET = {
    'A': {'image': 'asl_a.jpg', 'description': 'Fist with thumb extended'},
    'B': {'image': 'asl_b.jpg', 'description': 'Flat hand, palm forward'},
    'C': {'image': 'asl_c.jpg', 'description': 'Curved hand like letter C'},
    'D': {'image': 'asl_d.jpg', 'description': 'Index finger pointing up'},
    'E': {'image': 'asl_e.jpg', 'description': 'Fist with thumb tucked'},
    'F': {'image': 'asl_f.jpg', 'description': 'Index and thumb touching'},
    'G': {'image': 'asl_g.jpg', 'description': 'Index finger pointing sideways'},
    'H': {'image': 'asl_h.jpg', 'description': 'Index and middle finger pointing'},
    'I': {'image': 'asl_i.jpg', 'description': 'Pinkie finger up'},
    'J': {'image': 'asl_j.jpg', 'description': 'Pinkie finger tracing J'},
    'K': {'image': 'asl_k.jpg', 'description': 'Index and middle finger up'},
    'L': {'image': 'asl_l.jpg', 'description': 'Index finger and thumb extended'},
    'M': {'image': 'asl_m.jpg', 'description': 'Three fingers tucked under thumb'},
    'N': {'image': 'asl_n.jpg', 'description': 'Two fingers tucked under thumb'},
    'O': {'image': 'asl_o.jpg', 'description': 'Fingers curled into O shape'},
    'P': {'image': 'asl_p.jpg', 'description': 'Index finger pointing down'},
    'Q': {'image': 'asl_q.jpg', 'description': 'Index and thumb extended'},
    'R': {'image': 'asl_r.jpg', 'description': 'Index and middle finger crossed'},
    'S': {'image': 'asl_s.jpg', 'description': 'Fist'},
    'T': {'image': 'asl_t.jpg', 'description': 'Fist with thumb between index and middle'},
    'U': {'image': 'asl_u.jpg', 'description': 'Index and middle finger together'},
    'V': {'image': 'asl_v.jpg', 'description': 'Index and middle finger apart'},
    'W': {'image': 'asl_w.jpg', 'description': 'Three fingers up'},
    'X': {'image': 'asl_x.jpg', 'description': 'Index finger bent'},
    'Y': {'image': 'asl_y.jpg', 'description': 'Thumb and pinkie extended'},
    'Z': {'image': 'asl_z.jpg', 'description': 'Index finger tracing Z'},
    'DEL': {'image': 'asl_del.jpg', 'description': 'Delete/Backspace gesture'},
    'SPACE': {'image': 'asl_space.jpg', 'description': 'Space between words'},
    'NOTHING': {'image': 'asl_nothing.jpg', 'description': 'No sign/Empty gesture'}
}

# Translations
TRANSLATIONS = {
    'en': {
        'welcome': 'Welcome to ASL Learning',
        'login': 'Log In',
        'register': 'Register',
        'home': 'Home',
        'education': 'Education',
        'quiz': 'Quiz',
        'prediction_image': 'Prediction (Image)',
        'prediction_webcam': 'Prediction (Webcam)',
        'settings': 'Settings',
        'logout': 'Logout',
        'username': 'Username',
        'email': 'Email',
        'password': 'Password',
        'confirm_password': 'Confirm Password',
        'learn_asl': 'Learn American Sign Language',
        'alphabet': 'ASL Alphabet',
        'take_quiz': 'Take Quiz',
        'upload_image': 'Upload Image',
        'predict': 'Predict',
        'start_webcam': 'Start Webcam',
        'language': 'Language',
        'theme': 'Theme',
        'light_mode': 'Light Mode',
        'dark_mode': 'Dark Mode',
        'save_settings': 'Save Settings'
    },
    'fr': {
        'welcome': 'Bienvenue à l\'apprentissage LSF',
        'login': 'Se connecter',
        'register': 'S\'inscrire',
        'home': 'Accueil',
        'education': 'Éducation',
        'quiz': 'Quiz',
        'prediction_image': 'Prédiction (Image)',
        'prediction_webcam': 'Prédiction (Webcam)',
        'settings': 'Paramètres',
        'logout': 'Déconnexion',
        'username': 'Nom d\'utilisateur',
        'email': 'Email',
        'password': 'Mot de passe',
        'confirm_password': 'Confirmer le mot de passe',
        'learn_asl': 'Apprendre la Langue des Signes Américaine',
        'alphabet': 'Alphabet LSF',
        'take_quiz': 'Faire le Quiz',
        'upload_image': 'Télécharger une image',
        'predict': 'Prédire',
        'start_webcam': 'Démarrer la webcam',
        'language': 'Langue',
        'theme': 'Thème',
        'light_mode': 'Mode Clair',
        'dark_mode': 'Mode Sombre',
        'save_settings': 'Sauvegarder les paramètres'
    }
}

def get_translation(key, language='en'):
    return TRANSLATIONS.get(language, {}).get(key, TRANSLATIONS['en'].get(key, key))

# Routes
@app.route('/')
def landing():
    if 'user_id' in session:
        return redirect(url_for('home'))
    return render_template('landing.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['language'] = user.language
            session['theme'] = user.theme
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return render_template('register.html')
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('landing'))

@app.route('/home')
def home():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    return render_template('home.html')

@app.route('/education')
def education():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    return render_template('education.html', alphabet=ASL_ALPHABET)

@app.route('/quiz')
def quiz():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    return render_template('quiz.html', alphabet=ASL_ALPHABET)

@app.route('/prediction-image')
def prediction_image():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    return render_template('prediction_image.html')

@app.route('/prediction-webcam')
def prediction_webcam():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    return render_template('prediction_webcam.html')

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    if 'user_id' not in session:
        return redirect(url_for('landing'))
    
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        language = request.form.get('language', 'en')
        theme = request.form.get('theme', 'light')
        
        user.language = language
        user.theme = theme
        session['language'] = language
        session['theme'] = theme
        
        db.session.commit()
        flash('Settings saved successfully!', 'success')
        return redirect(url_for('settings'))
    
    return render_template('settings.html', user=user)

@app.route('/test_webcam.html')
def test_webcam():
    """Route pour servir le fichier de test webcam"""
    return app.send_static_file('test_webcam.html')

@app.route('/webcam_test_simple.html')
def webcam_test_simple():
    """Route pour servir le fichier de test webcam simple"""
    return app.send_static_file('webcam_test_simple.html')

@app.route('/webcam_debug.html')
def webcam_debug():
    """Route pour servir le fichier de debug webcam"""
    return app.send_static_file('webcam_debug.html')

# API Routes
@app.route('/api/predict-image', methods=['POST'])
def predict_image():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No image selected'}), 400
    
    try:
        # Sauvegarder temporairement le fichier
        filename = secure_filename(file.filename)
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], f'temp_{filename}')
        file.save(temp_path)
        
        # Utiliser le modèle ML pour la prédiction
        predicted_letter, confidence = asl_predictor.predict_from_file(temp_path)
        
        # Supprimer le fichier temporaire
        os.remove(temp_path)
        
        if predicted_letter is None:
            return jsonify({'error': 'Failed to process image'}), 500
        
        return jsonify({
            'predicted_letter': predicted_letter,
            'confidence': round(confidence, 3)
        })
        
    except Exception as e:
        print(f"Erreur lors de la prédiction d'image: {e}")
        return jsonify({'error': 'Failed to process image'}), 500

@app.route('/api/predict-webcam', methods=['POST'])
def predict_webcam():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    if 'image' not in data:
        return jsonify({'error': 'No image data provided'}), 400
    
    try:
        # Utiliser le modèle ML pour la prédiction à partir de l'image base64
        predicted_letter, confidence = asl_predictor.predict_from_base64(data['image'])
        
        if predicted_letter is None:
            return jsonify({'error': 'Failed to process webcam image'}), 500
        
        return jsonify({
            'predicted_letter': predicted_letter,
            'confidence': round(confidence, 3)
        })
        
    except Exception as e:
        print(f"Erreur lors de la prédiction webcam: {e}")
        return jsonify({'error': 'Failed to process webcam image'}), 500

@app.route('/api/quiz-questions')
def get_quiz_questions():
    """API endpoint pour récupérer les questions du quiz avec les vraies images ASL"""
    if 'user_id' not in session:
        return jsonify({'error': 'Non autorisé'}), 401
    
    # Séquence des classes selon le modèle ML (A-Z + classes spéciales)
    asl_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                   'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
                   'DEL', 'SPACE', 'NOTHING']
    
    import random
    
    # Créer 10 questions aléatoires
    questions = []
    selected_letters = random.sample(asl_letters, 10)
    
    for i, correct_letter in enumerate(selected_letters):
        # Générer des options incorrectes
        other_letters = [letter for letter in asl_letters if letter != correct_letter]
        wrong_options = random.sample(other_letters, 3)
        
        # Mélanger les options
        options = [correct_letter] + wrong_options
        random.shuffle(options)
        
        question = {
            "id": i + 1,
            "image": f"asl_{correct_letter.lower()}.jpg",
            "question": f"Quelle lettre représente ce signe ASL ?",
            "options": options,
            "correct_answer": correct_letter,
            "explanation": f"Ce signe représente la lettre '{correct_letter}' en American Sign Language."
        }
        
        questions.append(question)
    
    return jsonify({
        'questions': questions,
        'total_questions': len(questions),
        'description': 'Quiz ASL avec les vraies images du dataset d\'entraînement'
    })
    
    # Generate 5 random quiz questions
    import random
    letters = list(ASL_ALPHABET.keys())
    questions = []
    
    for _ in range(5):
        correct_letter = random.choice(letters)
        wrong_letters = random.sample([l for l in letters if l != correct_letter], 3)
        options = [correct_letter] + wrong_letters
        random.shuffle(options)
        
        questions.append({
            'letter': correct_letter,
            'image': ASL_ALPHABET[correct_letter]['image'],
            'options': options,
            'correct_answer': correct_letter
        })
    
    return jsonify({'questions': questions})

@app.route('/api/save-quiz-score', methods=['POST'])
def save_quiz_score():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    score = data.get('score', 0)
    total_questions = data.get('total_questions', 0)
    
    quiz_score = QuizScore(
        user_id=session['user_id'],
        score=score,
        total_questions=total_questions
    )
    db.session.add(quiz_score)
    db.session.commit()
    
    return jsonify({'message': 'Score saved successfully'})

# Template context processor
@app.context_processor
def inject_user():
    return {
        'current_user': User.query.get(session.get('user_id')) if 'user_id' in session else None,
        'translations': TRANSLATIONS.get(session.get('language', 'en'), TRANSLATIONS['en']),
        'current_language': session.get('language', 'en'),
        'current_theme': session.get('theme', 'light')
    }

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
