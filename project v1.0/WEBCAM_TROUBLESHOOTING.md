# Dépannage Webcam - ASL Learning App

## 🎥 Problème : La webcam n'affiche rien

### Solutions à essayer :

#### 1. **Permissions du Navigateur**
- Cliquez sur l'icône de caméra dans la barre d'adresse
- Autorisez l'accès à la caméra
- Actualisez la page

#### 2. **HTTPS Requis**
- La webcam nécessite HTTPS ou localhost
- Si vous utilisez une adresse IP, utilisez HTTPS
- Pour le développement local, `http://localhost:5000` fonctionne

#### 3. **Test de la Webcam**
1. Ouvrez `http://localhost:5000/test_webcam.html` dans votre navigateur
2. Cliquez sur "Start Webcam"
3. Autorisez l'accès si demandé

#### 4. **Vérifications Navigateur**

**Chrome/Edge:**
- Allez dans `chrome://settings/content/camera`
- Vérifiez que l'accès à la caméra est autorisé
- Ajoutez `localhost:5000` aux sites autorisés

**Firefox:**
- Allez dans `about:preferences#privacy`
- Section "Permissions" → "Caméra"
- Autorisez pour localhost

#### 5. **Messages d'Erreur Courants**

**"NotAllowedError":**
- L'utilisateur a refusé l'accès à la caméra
- Solution : Autoriser l'accès et actualiser

**"NotFoundError":**
- Aucune caméra trouvée
- Solution : Connecter une caméra ou vérifier les pilotes

**"NotSupportedError":**
- Caméra non supportée ou pas HTTPS
- Solution : Utiliser HTTPS ou localhost

#### 6. **Test Manuel**

1. **Ouvrir la Console du Navigateur** (F12)
2. **Aller sur la page webcam** : `http://localhost:5000/prediction-webcam`
3. **Cliquer sur "Start Webcam"**
4. **Vérifier les messages dans la console**

#### 7. **Solutions Avancées**

**Si la webcam ne démarre pas :**
```javascript
// Dans la console du navigateur
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => console.log('Webcam OK:', stream))
  .catch(error => console.error('Webcam Error:', error));
```

**Vérifier les caméras disponibles :**
```javascript
// Dans la console du navigateur
navigator.mediaDevices.enumerateDevices()
  .then(devices => {
    const cameras = devices.filter(device => device.kind === 'videoinput');
    console.log('Caméras disponibles:', cameras);
  });
```

#### 8. **Alternative de Test**

Si la webcam ne fonctionne toujours pas, vous pouvez :
1. **Utiliser la prédiction d'image** : Uploader des photos de signes ASL
2. **Tester avec une autre caméra** : Webcam externe ou caméra de téléphone
3. **Utiliser un autre navigateur** : Chrome, Firefox, Edge

#### 9. **Configuration Serveur**

Pour un déploiement en production, assurez-vous d'utiliser HTTPS :
```bash
# Exemple avec Flask et SSL
flask run --host=0.0.0.0 --port=5000 --cert=adhoc
```

#### 10. **Logs de Débogage**

L'application affiche des messages détaillés dans la console :
- ✅ "Webcam is active!" - La webcam fonctionne
- ❌ "Unable to access webcam" - Problème d'accès
- 🔄 "Starting..." - La webcam démarre

---

## 🚀 Test Rapide

1. **Ouvrir** : `http://localhost:5000/test_webcam.html`
2. **Cliquer** : "Start Webcam"
3. **Autoriser** : L'accès à la caméra
4. **Vérifier** : Que la vidéo s'affiche
5. **Tester** : "Test Prediction" pour vérifier le modèle ML

Si ce test fonctionne, le problème est dans l'interface principale. Si ce test ne fonctionne pas, c'est un problème de permissions ou de configuration système.

---

## 📞 Support

Si le problème persiste :
1. Vérifiez que votre caméra fonctionne avec d'autres applications
2. Testez avec un autre navigateur
3. Vérifiez les paramètres de confidentialité de votre système
4. Consultez les logs de l'application dans la console du navigateur
