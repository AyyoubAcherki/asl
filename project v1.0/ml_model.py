"""
Module pour gérer le modèle ML de prédiction ASL
"""

import tensorflow as tf
import numpy as np
import cv2
from PIL import Image
import os

class ASLPredictor:
    def __init__(self, model_path='milleur_model_nadam.h5'):
        """
        Initialise le prédicteur ASL avec le modèle entraîné
        
        Args:
            model_path (str): Chemin vers le fichier du modèle .h5
        """
        self.model_path = model_path
        self.model = None
        # Le modèle a 29 classes: 26 lettres A-Z + 3 classes spéciales
        self.class_names = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
                           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
                           'DEL', 'NOTHING', 'SPACE']
        self.load_model()
    
    def load_model(self):
        """Charge le modèle TensorFlow/Keras"""
        try:
            if os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"✅ Modèle chargé avec succès depuis {self.model_path}")
            else:
                print(f"❌ Erreur: Le fichier modèle {self.model_path} n'existe pas")
                self.model = None
        except Exception as e:
            print(f"❌ Erreur lors du chargement du modèle: {e}")
            self.model = None
    
    def _find_hand_roi(self, image_rgb):
        """
        Détecte une région probable de main et renvoie l'image recadrée.
        Utilise un simple seuillage peau en espace HSV + plus grand contour.
        Si rien n'est détecté, renvoie l'image d'entrée.
        """
        try:
            # Convertir en HSV pour une détection de teinte/peau simple
            hsv = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2HSV)

            # Plages de peau approximatives en HSV (robustes mais simples)
            lower1 = np.array([0, 30, 60], dtype=np.uint8)
            upper1 = np.array([20, 170, 255], dtype=np.uint8)
            lower2 = np.array([160, 30, 60], dtype=np.uint8)
            upper2 = np.array([180, 170, 255], dtype=np.uint8)

            mask1 = cv2.inRange(hsv, lower1, upper1)
            mask2 = cv2.inRange(hsv, lower2, upper2)
            mask = cv2.bitwise_or(mask1, mask2)

            # Nettoyage du masque
            kernel = np.ones((5, 5), np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

            # Trouver le plus grand contour
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            if not contours:
                return image_rgb

            largest = max(contours, key=cv2.contourArea)
            x, y, w, h = cv2.boundingRect(largest)

            # Ignorer si trop petit (bruit)
            if w * h < 0.01 * (image_rgb.shape[0] * image_rgb.shape[1]):
                return image_rgb

            # Ajouter une marge autour de la boîte
            pad = int(0.15 * max(w, h))
            x0 = max(0, x - pad)
            y0 = max(0, y - pad)
            x1 = min(image_rgb.shape[1], x + w + pad)
            y1 = min(image_rgb.shape[0], y + h + pad)

            cropped = image_rgb[y0:y1, x0:x1]
            return cropped if cropped.size > 0 else image_rgb
        except Exception:
            # En cas d'échec, garder l'image entière
            return image_rgb

    def preprocess_image(self, image, target_size=(64, 64)):
        """
        Prétraite une image pour la prédiction
        
        Args:
            image: Image (PIL Image, numpy array, ou chemin de fichier)
            target_size: Taille cible pour le redimensionnement
            
        Returns:
            numpy array: Image prétraitée
        """
        try:
            # Si c'est un chemin de fichier
            if isinstance(image, str):
                image = Image.open(image)
            
            # Si c'est une PIL Image, convertir en numpy array
            if isinstance(image, Image.Image):
                image = np.array(image)
            
            # Convertir en RGB si nécessaire (le modèle attend 3 canaux)
            if len(image.shape) == 2:  # Image en niveaux de gris
                image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
            elif len(image.shape) == 3 and image.shape[2] == 4:  # Image RGBA
                image = cv2.cvtColor(image, cv2.COLOR_RGBA2RGB)
            elif len(image.shape) == 3 and image.shape[2] == 3:  # Image RGB
                pass  # Déjà en RGB
            else:
                # Convertir en RGB par défaut
                image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Détecter et recadrer la main si possible
            image = self._find_hand_roi(image)

            # Redimensionner l'image
            image = cv2.resize(image, target_size)
            
            # Normaliser les valeurs entre 0 et 1
            image = image.astype(np.float32) / 255.0
            
            # Ajouter une dimension pour le batch (1, height, width, channels)
            image = np.expand_dims(image, axis=0)
            
            return image
            
        except Exception as e:
            print(f"❌ Erreur lors du prétraitement de l'image: {e}")
            return None
    
    def predict_from_file(self, image_path):
        """
        Prédit la lettre ASL à partir d'un fichier image
        
        Args:
            image_path (str): Chemin vers l'image
            
        Returns:
            tuple: (lettre_prédite, confiance)
        """
        if self.model is None:
            return None, 0.0
        
        try:
            # Prétraiter l'image
            processed_image = self.preprocess_image(image_path)
            if processed_image is None:
                return None, 0.0
            
            # Faire la prédiction
            predictions = self.model.predict(processed_image, verbose=0)
            
            # Obtenir la classe avec la plus haute probabilité
            predicted_class_idx = np.argmax(predictions[0])
            confidence = float(predictions[0][predicted_class_idx])
            
            # Convertir l'index en lettre
            predicted_letter = self.class_names[predicted_class_idx]
            
            return predicted_letter, confidence
            
        except Exception as e:
            print(f"❌ Erreur lors de la prédiction: {e}")
            return None, 0.0
    
    def predict_from_array(self, image_array):
        """
        Prédit la lettre ASL à partir d'un array numpy
        
        Args:
            image_array (numpy array): Array de l'image
            
        Returns:
            tuple: (lettre_prédite, confiance)
        """
        if self.model is None:
            return None, 0.0
        
        try:
            # Prétraiter l'image
            processed_image = self.preprocess_image(image_array)
            if processed_image is None:
                return None, 0.0
            
            # Faire la prédiction
            predictions = self.model.predict(processed_image, verbose=0)
            
            # Obtenir la classe avec la plus haute probabilité
            predicted_class_idx = np.argmax(predictions[0])
            confidence = float(predictions[0][predicted_class_idx])
            
            # Convertir l'index en lettre
            predicted_letter = self.class_names[predicted_class_idx]
            
            return predicted_letter, confidence
            
        except Exception as e:
            print(f"❌ Erreur lors de la prédiction: {e}")
            return None, 0.0
    
    def predict_from_base64(self, base64_string):
        """
        Prédit la lettre ASL à partir d'une chaîne base64
        
        Args:
            base64_string (str): Image encodée en base64
            
        Returns:
            tuple: (lettre_prédite, confiance)
        """
        if self.model is None:
            return None, 0.0
        
        try:
            import base64
            from io import BytesIO
            
            # Décoder l'image base64
            image_data = base64.b64decode(base64_string.split(',')[1])
            image = Image.open(BytesIO(image_data))
            
            return self.predict_from_array(np.array(image))
            
        except Exception as e:
            print(f"❌ Erreur lors de la prédiction base64: {e}")
            return None, 0.0

# Instance globale du prédicteur
asl_predictor = ASLPredictor()
