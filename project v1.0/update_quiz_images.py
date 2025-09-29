#!/usr/bin/env python3
"""
Script pour mettre à jour les questions du quiz avec les vraies images ASL
"""

import os
import json
from pathlib import Path

def create_quiz_questions():
    """Crée les questions du quiz avec les vraies images ASL"""
    
    # Séquence des classes selon le modèle ML (A-Z)
    asl_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                   'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    
    questions = []
    
    # Créer des questions pour chaque lettre
    for i, correct_letter in enumerate(asl_letters):
        # Générer des options incorrectes (3 autres lettres aléatoires)
        import random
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
    
    return questions

def save_quiz_questions():
    """Sauvegarde les questions du quiz dans un fichier JSON"""
    
    questions = create_quiz_questions()
    
    quiz_data = {
        "questions": questions,
        "total_questions": len(questions),
        "description": "Quiz ASL avec les vraies images du dataset d'entraînement"
    }
    
    # Sauvegarder dans un fichier JSON
    with open("quiz_questions.json", "w", encoding="utf-8") as f:
        json.dump(quiz_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ {len(questions)} questions de quiz créées et sauvegardées")
    print("📁 Fichier: quiz_questions.json")
    
    return quiz_data

def update_app_quiz():
    """Met à jour la fonction de quiz dans app.py pour utiliser les vraies images"""
    
    print("\n🔄 Mise à jour de la fonction de quiz dans app.py...")
    
    # Lire le fichier app.py
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # Nouvelle fonction de quiz avec les vraies images
    new_quiz_function = '''@app.route('/api/quiz-questions')
def get_quiz_questions():
    """API endpoint pour récupérer les questions du quiz avec les vraies images ASL"""
    if 'user_id' not in session:
        return jsonify({'error': 'Non autorisé'}), 401
    
    # Séquence des classes selon le modèle ML (A-Z)
    asl_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                   'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    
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
    })'''
    
    # Remplacer l'ancienne fonction de quiz
    import re
    pattern = r"@app\.route\('/api/quiz-questions'\).*?return jsonify\(.*?\)"
    new_content = re.sub(pattern, new_quiz_function, content, flags=re.DOTALL)
    
    # Sauvegarder le fichier modifié
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(new_content)
    
    print("✅ Fonction de quiz mise à jour dans app.py")

def main():
    """Fonction principale"""
    print("🚀 Mise à jour du quiz ASL avec les vraies images")
    print("=" * 60)
    
    # Créer et sauvegarder les questions
    quiz_data = save_quiz_questions()
    
    # Mettre à jour l'application
    update_app_quiz()
    
    print("\n🎉 Quiz ASL mis à jour avec succès!")
    print("📊 Statistiques:")
    print(f"   📝 Questions créées: {quiz_data['total_questions']}")
    print(f"   🖼️  Images utilisées: Vraies images du dataset")
    print(f"   🎯 Séquence: A-Z (selon le modèle ML)")
    
    print("\n🎯 Prochaines étapes:")
    print("1. Redémarrez l'application Flask")
    print("2. Allez sur http://localhost:5000/quiz")
    print("3. Testez le quiz avec les vraies images ASL")
    print("4. Vérifiez que les prédictions correspondent aux images")

if __name__ == "__main__":
    main()
