#!/usr/bin/env python3
"""
Script pour copier les images des classes spéciales (del, space, nothing)
depuis le dataset d'entraînement vers l'application web.
"""

import os
import shutil
from pathlib import Path

def copy_special_classes():
    """Copie les images des classes spéciales depuis le dataset vers l'application"""
    
    # Chemin source (dataset d'entraînement)
    source_dir = Path("C:/Users/Probook/Desktop/asl_alphabet_train")
    
    # Chemin destination (images de l'application)
    dest_dir = Path("static/images")
    
    # Classes spéciales à ajouter
    special_classes = {
        'del': 'del1.jpg',
        'space': 'space1.jpg', 
        'nothing': 'nothing1.jpg'
    }
    
    print("🔄 Copie des classes spéciales depuis le dataset d'entraînement...")
    print(f"📁 Source: {source_dir}")
    print(f"📁 Destination: {dest_dir}")
    print("=" * 60)
    
    copied_count = 0
    failed_count = 0
    
    for class_name, image_name in special_classes.items():
        try:
            # Chemin source pour cette classe
            source_class_dir = source_dir / class_name
            source_image = source_class_dir / image_name
            
            if not source_class_dir.exists():
                print(f"❌ Dossier {class_name} non trouvé: {source_class_dir}")
                failed_count += 1
                continue
                
            if not source_image.exists():
                print(f"❌ Image {image_name} non trouvée dans {source_class_dir}")
                failed_count += 1
                continue
            
            # Chemin destination
            dest_image = dest_dir / f"asl_{class_name}.jpg"
            
            # Copier l'image
            shutil.copy2(source_image, dest_image)
            print(f"✅ {class_name}: {image_name} → asl_{class_name}.jpg")
            copied_count += 1
            
        except Exception as e:
            print(f"❌ Erreur pour {class_name}: {e}")
            failed_count += 1
    
    print("=" * 60)
    print(f"📊 Résumé:")
    print(f"   ✅ Images copiées: {copied_count}")
    print(f"   ❌ Échecs: {failed_count}")
    print(f"   📈 Taux de succès: {(copied_count/(copied_count+failed_count)*100):.1f}%")
    
    if copied_count > 0:
        print("\n🎉 Classes spéciales ajoutées avec succès!")
        print("🔄 Redémarrez l'application pour voir les nouvelles classes.")
    else:
        print("\n⚠️  Aucune image n'a été copiée. Vérifiez les chemins.")

def verify_special_images():
    """Vérifie que les images des classes spéciales ont été copiées correctement"""
    
    dest_dir = Path("static/images")
    special_classes = ['del', 'space', 'nothing']
    
    print("\n🔍 Vérification des classes spéciales...")
    print("=" * 40)
    
    missing_images = []
    existing_images = []
    
    for class_name in special_classes:
        image_path = dest_dir / f"asl_{class_name}.jpg"
        if image_path.exists():
            size = image_path.stat().st_size
            print(f"✅ {class_name}: asl_{class_name}.jpg ({size:,} bytes)")
            existing_images.append(class_name)
        else:
            print(f"❌ {class_name}: asl_{class_name}.jpg (manquant)")
            missing_images.append(class_name)
    
    print("=" * 40)
    print(f"📊 Vérification terminée:")
    print(f"   ✅ Images présentes: {len(existing_images)}")
    print(f"   ❌ Images manquantes: {len(missing_images)}")
    
    if missing_images:
        print(f"   📝 Classes manquantes: {', '.join(missing_images)}")

if __name__ == "__main__":
    print("🚀 Script de copie des classes spéciales ASL")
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
    copy_special_classes()
    
    # Vérifier le résultat
    verify_special_images()
    
    print("\n🎯 Prochaines étapes:")
    print("1. Mettre à jour les données de l'alphabet dans app.py")
    print("2. Mettre à jour le modèle ML pour inclure les nouvelles classes")
    print("3. Redémarrer l'application Flask")
    print("4. Tester les nouvelles classes dans l'application")

