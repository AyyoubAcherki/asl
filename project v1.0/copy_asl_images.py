#!/usr/bin/env python3
"""
Script pour copier les vraies images ASL depuis le dataset d'entraînement
vers l'application web, en suivant la séquence du modèle ML.
"""

import os
import shutil
from pathlib import Path

def copy_asl_images():
    """Copie les images ASL depuis le dataset vers l'application"""
    
    # Chemin source (dataset d'entraînement)
    source_dir = Path("C:/Users/Probook/Desktop/asl_alphabet_train")
    
    # Chemin destination (images de l'application)
    dest_dir = Path("static/images")
    
    # Séquence des classes selon le modèle ML (A-Z + classes spéciales)
    asl_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                   'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
                   'DEL', 'SPACE', 'NOTHING']
    
    print("🔄 Copie des images ASL depuis le dataset d'entraînement...")
    print(f"📁 Source: {source_dir}")
    print(f"📁 Destination: {dest_dir}")
    print("=" * 60)
    
    copied_count = 0
    failed_count = 0
    
    for letter in asl_letters:
        try:
            # Mapper les noms des classes spéciales
            if letter == 'DEL':
                source_letter_dir = source_dir / 'del'
                dest_name = 'asl_del.jpg'
            elif letter == 'SPACE':
                source_letter_dir = source_dir / 'space'
                dest_name = 'asl_space.jpg'
            elif letter == 'NOTHING':
                source_letter_dir = source_dir / 'nothing'
                dest_name = 'asl_nothing.jpg'
            else:
                source_letter_dir = source_dir / letter
                dest_name = f"asl_{letter.lower()}.jpg"
            
            if not source_letter_dir.exists():
                print(f"❌ Dossier {letter} non trouvé: {source_letter_dir}")
                failed_count += 1
                continue
            
            # Chercher la première image disponible
            source_image = None
            if letter in ['DEL', 'SPACE', 'NOTHING']:
                # Pour les classes spéciales, chercher del1.jpg, space1.jpg, nothing1.jpg
                class_name = letter.lower()
                for i in range(1, 100):
                    potential_image = source_letter_dir / f"{class_name}{i}.jpg"
                    if potential_image.exists():
                        source_image = potential_image
                        break
            else:
                # Pour les lettres, chercher A1.jpg, B1.jpg, etc.
                for i in range(1, 100):
                    potential_image = source_letter_dir / f"{letter}{i}.jpg"
                    if potential_image.exists():
                        source_image = potential_image
                        break
            
            if not source_image:
                print(f"❌ Aucune image trouvée pour {letter}")
                failed_count += 1
                continue
            
            # Chemin destination
            dest_image = dest_dir / dest_name
            
            # Copier l'image
            shutil.copy2(source_image, dest_image)
            print(f"✅ {letter}: {source_image.name} → {dest_name}")
            copied_count += 1
            
        except Exception as e:
            print(f"❌ Erreur pour {letter}: {e}")
            failed_count += 1
    
    print("=" * 60)
    print(f"📊 Résumé:")
    print(f"   ✅ Images copiées: {copied_count}")
    print(f"   ❌ Échecs: {failed_count}")
    print(f"   📈 Taux de succès: {(copied_count/(copied_count+failed_count)*100):.1f}%")
    
    if copied_count > 0:
        print("\n🎉 Images ASL mises à jour avec succès!")
        print("🔄 Redémarrez l'application pour voir les nouvelles images.")
    else:
        print("\n⚠️  Aucune image n'a été copiée. Vérifiez les chemins.")

def verify_images():
    """Vérifie que les images ont été copiées correctement"""
    
    dest_dir = Path("static/images")
    asl_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                   'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    
    print("\n🔍 Vérification des images copiées...")
    print("=" * 40)
    
    missing_images = []
    existing_images = []
    
    for letter in asl_letters:
        image_path = dest_dir / f"asl_{letter.lower()}.jpg"
        if image_path.exists():
            size = image_path.stat().st_size
            print(f"✅ {letter}: asl_{letter.lower()}.jpg ({size:,} bytes)")
            existing_images.append(letter)
        else:
            print(f"❌ {letter}: asl_{letter.lower()}.jpg (manquant)")
            missing_images.append(letter)
    
    print("=" * 40)
    print(f"📊 Vérification terminée:")
    print(f"   ✅ Images présentes: {len(existing_images)}")
    print(f"   ❌ Images manquantes: {len(missing_images)}")
    
    if missing_images:
        print(f"   📝 Lettres manquantes: {', '.join(missing_images)}")

if __name__ == "__main__":
    print("🚀 Script de copie des images ASL")
    print("=" * 60)
    
    # Vérifier que le dossier source existe
    source_dir = Path("C:/Users/Probook/Desktop/asl_alphabet_train")
    if not source_dir.exists():
        print(f"❌ Erreur: Le dossier source n'existe pas: {source_dir}")
        print("Vérifiez le chemin vers votre dataset d'entraînement.")
        exit(1)
    
    # Vérifier que le dossier destination existe
    dest_dir = Path("static/images")
    if not dest_dir.exists():
        print(f"❌ Erreur: Le dossier destination n'existe pas: {dest_dir}")
        print("Assurez-vous d'être dans le répertoire de l'application.")
        exit(1)
    
    # Copier les images
    copy_asl_images()
    
    # Vérifier le résultat
    verify_images()
    
    print("\n🎯 Prochaines étapes:")
    print("1. Redémarrez l'application Flask")
    print("2. Allez sur http://localhost:5000/education")
    print("3. Vérifiez que les vraies images ASL s'affichent")
    print("4. Testez la prédiction avec les nouvelles images")
