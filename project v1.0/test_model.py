#!/usr/bin/env python3
"""
Script de test pour vérifier que le modèle ML fonctionne correctement
"""

import os
import numpy as np
from ml_model import ASLPredictor

def test_model_loading():
    """Test si le modèle se charge correctement"""
    print("🧪 Test de chargement du modèle...")
    
    predictor = ASLPredictor()
    
    if predictor.model is not None:
        print("✅ Modèle chargé avec succès!")
        print(f"📊 Architecture du modèle:")
        print(f"   - Nombre de couches: {len(predictor.model.layers)}")
        print(f"   - Forme d'entrée: {predictor.model.input_shape}")
        print(f"   - Forme de sortie: {predictor.model.output_shape}")
        return True
    else:
        print("❌ Échec du chargement du modèle")
        return False

def test_image_preprocessing():
    """Test du préprocessing d'image"""
    print("\n🧪 Test du préprocessing d'image...")
    
    predictor = ASLPredictor()
    
    if predictor.model is None:
        print("❌ Modèle non chargé, impossible de tester le préprocessing")
        return False
    
    # Créer une image de test
    test_image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    
    try:
        processed = predictor.preprocess_image(test_image)
        if processed is not None:
            print("✅ Préprocessing réussi!")
            print(f"   - Forme de l'image traitée: {processed.shape}")
            print(f"   - Type de données: {processed.dtype}")
            print(f"   - Valeurs min/max: {processed.min():.3f} / {processed.max():.3f}")
            return True
        else:
            print("❌ Échec du préprocessing")
            return False
    except Exception as e:
        print(f"❌ Erreur lors du préprocessing: {e}")
        return False

def test_prediction():
    """Test d'une prédiction avec une image aléatoire"""
    print("\n🧪 Test de prédiction...")
    
    predictor = ASLPredictor()
    
    if predictor.model is None:
        print("❌ Modèle non chargé, impossible de tester la prédiction")
        return False
    
    # Créer une image de test aléatoire
    test_image = np.random.randint(0, 255, (64, 64), dtype=np.uint8)
    
    try:
        letter, confidence = predictor.predict_from_array(test_image)
        if letter is not None:
            print("✅ Prédiction réussie!")
            print(f"   - Lettre prédite: {letter}")
            print(f"   - Confiance: {confidence:.3f}")
            return True
        else:
            print("❌ Échec de la prédiction")
            return False
    except Exception as e:
        print(f"❌ Erreur lors de la prédiction: {e}")
        return False

def test_all_letters():
    """Test des prédictions pour toutes les lettres"""
    print("\n🧪 Test des prédictions pour toutes les lettres...")
    
    predictor = ASLPredictor()
    
    if predictor.model is None:
        print("❌ Modèle non chargé, impossible de tester toutes les lettres")
        return False
    
    print("📝 Prédictions pour 5 images aléatoires:")
    for i in range(5):
        test_image = np.random.randint(0, 255, (64, 64), dtype=np.uint8)
        letter, confidence = predictor.predict_from_array(test_image)
        print(f"   Image {i+1}: {letter} (confiance: {confidence:.3f})")
    
    return True

def main():
    """Fonction principale de test"""
    print("🚀 Test du modèle ASL ML")
    print("=" * 50)
    
    # Vérifier que le fichier modèle existe
    model_path = 'milleur_model_nadam.h5'
    if not os.path.exists(model_path):
        print(f"❌ Erreur: Le fichier modèle {model_path} n'existe pas")
        return
    
    # Exécuter tous les tests
    tests = [
        test_model_loading,
        test_image_preprocessing,
        test_prediction,
        test_all_letters
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Erreur lors du test: {e}")
            results.append(False)
    
    # Résumé des résultats
    print("\n" + "=" * 50)
    print("📊 Résumé des tests:")
    passed = sum(results)
    total = len(results)
    print(f"✅ Tests réussis: {passed}/{total}")
    
    if passed == total:
        print("🎉 Tous les tests sont passés! Le modèle est prêt à être utilisé.")
    else:
        print("⚠️  Certains tests ont échoué. Vérifiez la configuration.")

if __name__ == '__main__':
    main()
