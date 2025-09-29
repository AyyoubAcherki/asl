// ASL Learning App - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    setupMobileMenu();
    setupThemeToggle();
    setupLanguageToggle();
    setupAlphabetCards();
    setupQuiz();
    setupImageUpload();
    setupWebcam();
    setupSettings();
}

// Mobile Menu Toggle
function setupMobileMenu() {
    const mobileToggle = document.getElementById('mobile-menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    if (mobileToggle && sidebar) {
        mobileToggle.addEventListener('click', function() {
            sidebar.classList.toggle('open');
        });
        
        // Close sidebar when clicking outside
        document.addEventListener('click', function(e) {
            if (!sidebar.contains(e.target) && !mobileToggle.contains(e.target)) {
                sidebar.classList.remove('open');
            }
        });
    }
}

// Theme Toggle
function setupThemeToggle() {
    const themeToggle = document.getElementById('theme-toggle');
    
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            // Update toggle state
            themeToggle.classList.toggle('active', newTheme === 'dark');
            
            // Update settings form if exists
            const themeInput = document.querySelector('input[name="theme"]');
            if (themeInput) {
                themeInput.value = newTheme;
            }
        });
        
        // Load saved theme
        const savedTheme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-theme', savedTheme);
        themeToggle.classList.toggle('active', savedTheme === 'dark');
    }
}

// Language Toggle
function setupLanguageToggle() {
    const languageSelect = document.getElementById('language-select');
    
    if (languageSelect) {
        languageSelect.addEventListener('change', function() {
            const selectedLanguage = this.value;
            
            // Update all text elements with translations
            updateLanguage(selectedLanguage);
            
            // Save to localStorage
            localStorage.setItem('language', selectedLanguage);
        });
        
        // Load saved language
        const savedLanguage = localStorage.getItem('language') || 'en';
        languageSelect.value = savedLanguage;
        updateLanguage(savedLanguage);
    }
}

// Update language throughout the app
function updateLanguage(language) {
    // This would typically make an AJAX request to get translations
    // For now, we'll just update the document language attribute
    document.documentElement.lang = language;
    
    // Update any language-specific elements
    const elements = document.querySelectorAll('[data-translate]');
    elements.forEach(element => {
        const key = element.getAttribute('data-translate');
        // In a real app, you'd fetch the translation from a translations object
        // element.textContent = translations[language][key];
    });
}

// Alphabet Cards
function setupAlphabetCards() {
    const alphabetCards = document.querySelectorAll('.alphabet-card');
    
    alphabetCards.forEach(card => {
        card.addEventListener('click', function() {
            const letter = this.querySelector('.alphabet-letter').textContent;
            showLetterModal(letter);
        });
    });
}

function showLetterModal(letter) {
    // Create modal for letter details
    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h2>Letter ${letter}</h2>
                <button class="modal-close">&times;</button>
            </div>
            <div class="modal-body">
                <div class="letter-detail">
                    <div class="letter-image-large">
                        <img src="/static/images/asl_${letter.toLowerCase()}.jpg" 
                             alt="ASL sign for ${letter}" 
                             onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">
                        <div class="placeholder-image" style="display: none;">
                            <span>${letter}</span>
                        </div>
                    </div>
                    <div class="letter-description">
                        <p>This is the American Sign Language sign for the letter <strong>${letter}</strong>.</p>
                        <p>Practice making this sign with your hand.</p>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    // Add modal styles
    const style = document.createElement('style');
    style.textContent = `
        .modal {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.5);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 2000;
        }
        .modal-content {
            background-color: var(--white);
            border-radius: var(--radius-lg);
            max-width: 500px;
            width: 90%;
            max-height: 80vh;
            overflow-y: auto;
        }
        .modal-header {
            padding: var(--spacing-6);
            border-bottom: 1px solid var(--gray-200);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .modal-close {
            background: none;
            border: none;
            font-size: 1.5rem;
            cursor: pointer;
            color: var(--gray-500);
        }
        .modal-body {
            padding: var(--spacing-6);
        }
        .letter-image-large {
            width: 200px;
            height: 200px;
            margin: 0 auto var(--spacing-4);
            border-radius: var(--radius-lg);
            background-color: var(--gray-100);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 4rem;
            color: var(--primary-blue);
        }
        .letter-image-large img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            border-radius: var(--radius-lg);
        }
    `;
    document.head.appendChild(style);
    
    // Close modal functionality
    modal.querySelector('.modal-close').addEventListener('click', () => {
        document.body.removeChild(modal);
        document.head.removeChild(style);
    });
    
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            document.body.removeChild(modal);
            document.head.removeChild(style);
        }
    });
}

// Quiz Functionality
function setupQuiz() {
    const quizContainer = document.querySelector('.quiz-container');
    if (!quizContainer) return;
    
    let currentQuestion = 0;
    let questions = [];
    let score = 0;
    
    // Load quiz questions
    loadQuizQuestions();
    
    function loadQuizQuestions() {
        fetch('/api/quiz-questions')
            .then(response => response.json())
            .then(data => {
                questions = data.questions;
                displayQuestion();
            })
            .catch(error => {
                console.error('Error loading quiz questions:', error);
                showError('Failed to load quiz questions');
            });
    }
    
    function displayQuestion() {
        if (currentQuestion >= questions.length) {
            showQuizResults();
            return;
        }
        
        const question = questions[currentQuestion];
        const questionElement = document.getElementById('quiz-question');
        
        if (questionElement) {
            questionElement.innerHTML = `
                <div class="quiz-image">
                    <img src="/static/images/${question.image}" 
                         alt="ASL sign" 
                         onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">
                    <div class="placeholder-image" style="display: none;">
                        <span>${question.letter}</span>
                    </div>
                </div>
                <h3>What letter is this ASL sign?</h3>
                <div class="quiz-options">
                    ${question.options.map(option => `
                        <button class="quiz-option" data-option="${option}">
                            ${option}
                        </button>
                    `).join('')}
                </div>
                <div class="quiz-progress">
                    Question ${currentQuestion + 1} of ${questions.length}
                </div>
            `;
            
            // Add click handlers to options
            const options = questionElement.querySelectorAll('.quiz-option');
            options.forEach(option => {
                option.addEventListener('click', function() {
                    selectAnswer(this.dataset.option, question.correct_answer);
                });
            });
        }
    }
    
    function selectAnswer(selectedAnswer, correctAnswer) {
        const options = document.querySelectorAll('.quiz-option');
        
        // Disable all options
        options.forEach(option => {
            option.disabled = true;
            if (option.dataset.option === correctAnswer) {
                option.classList.add('correct');
            } else if (option.dataset.option === selectedAnswer && selectedAnswer !== correctAnswer) {
                option.classList.add('incorrect');
            }
        });
        
        // Update score
        if (selectedAnswer === correctAnswer) {
            score++;
        }
        
        // Move to next question after delay
        setTimeout(() => {
            currentQuestion++;
            displayQuestion();
        }, 2000);
    }
    
    function showQuizResults() {
        const questionElement = document.getElementById('quiz-question');
        if (questionElement) {
            questionElement.innerHTML = `
                <div class="quiz-results">
                    <h2>Quiz Complete!</h2>
                    <div class="score-display">
                        <div class="score-circle">
                            <span class="score-number">${score}</span>
                            <span class="score-total">/${questions.length}</span>
                        </div>
                        <p class="score-percentage">${Math.round((score / questions.length) * 100)}%</p>
                    </div>
                    <p class="score-message">
                        ${score === questions.length ? 'Perfect! You know your ASL alphabet!' : 
                          score >= questions.length * 0.8 ? 'Great job! Keep practicing!' :
                          score >= questions.length * 0.6 ? 'Good effort! Try again to improve!' :
                          'Keep practicing! You\'ll get better!'}
                    </p>
                    <button class="btn btn-primary" onclick="restartQuiz()">Take Quiz Again</button>
                </div>
            `;
            
            // Save score
            saveQuizScore(score, questions.length);
        }
    }
    
    function saveQuizScore(score, total) {
        fetch('/api/save-quiz-score', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                score: score,
                total_questions: total
            })
        })
        .catch(error => console.error('Error saving quiz score:', error));
    }
    
    // Make restartQuiz globally available
    window.restartQuiz = function() {
        currentQuestion = 0;
        score = 0;
        loadQuizQuestions();
    };
}

// Image Upload and Prediction
function setupImageUpload() {
    const uploadArea = document.querySelector('.upload-area');
    const fileInput = document.getElementById('image-input');
    const predictBtn = document.getElementById('predict-btn');
    
    if (uploadArea && fileInput) {
        // Click to upload
        uploadArea.addEventListener('click', () => fileInput.click());
        
        // Drag and drop
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });
        
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                handleFileSelect(files[0]);
            }
        });
        
        // File input change
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                handleFileSelect(e.target.files[0]);
            }
        });
    }
    
    if (predictBtn) {
        predictBtn.addEventListener('click', predictImage);
    }
    
    function handleFileSelect(file) {
        if (!file.type.startsWith('image/')) {
            showError('Please select an image file');
            return;
        }
        
        // Display preview
        const reader = new FileReader();
        reader.onload = (e) => {
            const preview = document.getElementById('image-preview');
            if (preview) {
                preview.innerHTML = `
                    <img src="${e.target.result}" alt="Uploaded image" style="max-width: 100%; max-height: 300px; border-radius: var(--radius-md);">
                `;
            }
        };
        reader.readAsDataURL(file);
    }
    
    function predictImage() {
        const fileInput = document.getElementById('image-input');
        if (!fileInput.files.length) {
            showError('Please select an image first');
            return;
        }
        
        const formData = new FormData();
        formData.append('image', fileInput.files[0]);
        
        // Show loading
        const resultDiv = document.getElementById('prediction-result');
        if (resultDiv) {
            resultDiv.innerHTML = '<div class="spinner"></div>';
        }
        
        fetch('/api/predict-image', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showError(data.error);
            } else {
                showPredictionResult(data.predicted_letter, data.confidence);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showError('Failed to predict image');
        });
    }
    
    function showPredictionResult(letter, confidence) {
        const resultDiv = document.getElementById('prediction-result');
        if (resultDiv) {
            resultDiv.innerHTML = `
                <div class="prediction-result">
                    <div class="predicted-letter">${letter}</div>
                    <div class="confidence-score">Confidence: ${(confidence * 100).toFixed(1)}%</div>
                </div>
            `;
        }
    }
}

// Helpers for webcam permissions and diagnostics
function ensureSecureContext() {
    const isLocalhost = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
    return window.isSecureContext || isLocalhost;
}

async function checkCameraPermission() {
    if (!navigator.permissions || !navigator.permissions.query) return null;
    try {
        const status = await navigator.permissions.query({ name: 'camera' });
        return status.state; // 'granted' | 'denied' | 'prompt'
    } catch (e) {
        return null;
    }
}

async function diagnoseGetUserMediaError(error) {
    const name = error && error.name ? error.name : 'UnknownError';
    switch (name) {
        case 'NotAllowedError':
        case 'PermissionDeniedError':
            return "Accès refusé. Autorisez la caméra dans le navigateur (cadenas → Caméra → Autoriser) et dans Windows > Confidentialité.";
        case 'NotFoundError':
        case 'DevicesNotFoundError':
            return "Aucune caméra détectée. Branchez/activez la webcam ou vérifiez les pilotes.";
        case 'NotReadableError':
        case 'TrackStartError':
            return "La caméra est occupée par une autre application (Teams/Zoom/OBS). Fermez-les puis réessayez.";
        case 'OverconstrainedError':
            return "Contraintes vidéo incompatibles (résolution/appareil). Réessayez avec des contraintes simples.";
        case 'NotSupportedError':
        case 'SecurityError':
            return "Contexte non sécurisé. Ouvrez via http://localhost ou en HTTPS (pas file://).";
        case 'AbortError':
            return "Initialisation annulée. Réessayez.";
        default:
            return "Erreur caméra inconnue. Vérifiez permissions, pilotes et qu'aucune autre app n'utilise la caméra.";
    }
}

// Webcam Functionality
function setupWebcam() {
    const startBtn = document.getElementById('start-webcam-btn');
    const stopBtn = document.getElementById('stop-webcam-btn');
    const predictBtn = document.getElementById('predict-webcam-btn');
    const captureBtn = document.getElementById('capture-photo-btn');
    const cameraSelect = document.getElementById('camera-select');
    const video = document.getElementById('webcam-video');
    const canvas = document.getElementById('webcam-canvas');
    const statusDiv = document.getElementById('webcam-status');
    const debugInfo = document.getElementById('webcam-debug-info');
    
    let stream = null;
    let isWebcamActive = false;
    let currentDeviceId = null;
    let lastWebcamError = null;
    let lastPermissionState = null;
    
    if (startBtn) {
        startBtn.addEventListener('click', toggleWebcam);
    }
    if (stopBtn) {
        stopBtn.addEventListener('click', stopWebcam);
    }
    
    if (predictBtn) {
        predictBtn.addEventListener('click', predictWebcam);
    }
    
    if (captureBtn) {
        captureBtn.addEventListener('click', capturePhoto);
    }
    
    function toggleWebcam() {
        if (!isWebcamActive) {
            startWebcam();
        } else {
            stopWebcam();
        }
    }
    
    async function populateCameras() {
        if (!cameraSelect) return;
        try {
            const devices = await navigator.mediaDevices.enumerateDevices();
            const cameras = devices.filter(d => d.kind === 'videoinput');
            cameraSelect.innerHTML = '';
            cameras.forEach((cam, idx) => {
                const option = document.createElement('option');
                option.value = cam.deviceId;
                option.textContent = cam.label || `Camera ${idx + 1}`;
                cameraSelect.appendChild(option);
            });
            if (cameras.length > 0) {
                currentDeviceId = cameras[0].deviceId;
                cameraSelect.value = currentDeviceId;
            }
            cameraSelect.disabled = cameras.length <= 1 ? true : false;
        } catch (e) {
            console.warn('Could not enumerate devices:', e);
        }
    }

    if (cameraSelect) {
        cameraSelect.addEventListener('change', () => {
            currentDeviceId = cameraSelect.value;
            if (isWebcamActive) {
                stopWebcam();
                startWebcam();
            }
        });
    }

    async function startWebcam() {
        // Vérifier que les éléments DOM existent
        if (!startBtn) {
            console.error('startBtn element not found');
            return;
        }
        if (!video) {
            console.error('video element not found');
            return;
        }
        
        // Show loading state
        startBtn.disabled = true;
        startBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Starting...';
        if (statusDiv) {
            statusDiv.className = 'alert alert-info';
            statusDiv.textContent = 'Demande d\'accès à la webcam...';
        }
        
        try {
            // Vérifier si getUserMedia est disponible (comme dans le test qui marche)
            if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
                throw new Error('getUserMedia n\'est pas supporté par ce navigateur');
            }
            
            // Demander l'accès à la webcam avec contraintes simples (comme le test)
            const constraints = { 
                video: { 
                    width: { ideal: 640 },
                    height: { ideal: 480 }
                } 
            };
            
            stream = await navigator.mediaDevices.getUserMedia(constraints);
            video.srcObject = stream;
            isWebcamActive = true;
            
            // Populate cameras after successful stream
            await populateCameras();
            
            startBtn.disabled = false;
            startBtn.innerHTML = '<i class="fas fa-stop"></i> Stop Webcam';
            startBtn.classList.add('btn-secondary');
            startBtn.classList.remove('btn-primary');
            if (stopBtn) stopBtn.disabled = false;
            
            // Update UI if function exists
            if (window.updateWebcamUI) {
                window.updateWebcamUI(true);
            }
            
            // Enable capture button
            if (captureBtn) {
                captureBtn.disabled = false;
            }
            if (predictBtn) predictBtn.disabled = false;
            if (statusDiv) {
                statusDiv.className = 'alert alert-success';
                statusDiv.textContent = `✅ Webcam active! Résolution: ${video.videoWidth || ''}x${video.videoHeight || ''}`;
            }
            updateDebug();
        } catch (error) {
            lastWebcamError = error;
            console.error('Error accessing webcam:', error);
            
            let errorMessage = '❌ Erreur d\'accès à la webcam: ';
            
            if (error.name === 'NotAllowedError') {
                errorMessage += 'Permission refusée. Veuillez autoriser l\'accès à la caméra et actualiser la page.';
            } else if (error.name === 'NotFoundError') {
                errorMessage += 'Aucune caméra trouvée. Vérifiez que votre caméra est connectée.';
            } else if (error.name === 'NotSupportedError') {
                errorMessage += 'Caméra non supportée. Utilisez HTTPS ou localhost.';
            } else if (error.name === 'NotReadableError') {
                errorMessage += 'Caméra déjà utilisée par une autre application.';
            } else {
                errorMessage += error.message;
            }
            
            showError(errorMessage);
            
            // Reset button state on error
            startBtn.disabled = false;
            startBtn.innerHTML = '<i class=\"fas fa-play\"></i> Start Webcam';
            startBtn.classList.add('btn-primary');
            startBtn.classList.remove('btn-secondary');
            
            // Disable capture button on error
            if (captureBtn) {
                captureBtn.disabled = true;
            }
            if (stopBtn) stopBtn.disabled = true;
            if (predictBtn) predictBtn.disabled = true;
            if (statusDiv) {
                statusDiv.className = 'alert alert-error';
                statusDiv.textContent = errorMessage;
            }
            updateDebug();
        }
    }
    
    function stopWebcam() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            stream = null;
        }
        video.srcObject = null;
        isWebcamActive = false;
        startBtn.innerHTML = '<i class="fas fa-play"></i> Start Webcam';
        startBtn.classList.add('btn-primary');
        startBtn.classList.remove('btn-secondary');
        if (stopBtn) stopBtn.disabled = true;
        
        // Update UI if function exists
        if (window.updateWebcamUI) {
            window.updateWebcamUI(false);
        }
        
        // Disable capture button
        if (captureBtn) {
            captureBtn.disabled = true;
        }
        if (predictBtn) predictBtn.disabled = true;
        if (statusDiv) {
            statusDiv.className = 'alert alert-info';
            statusDiv.textContent = 'Webcam arrêtée';
        }
        updateDebug();
    }
    
    function predictWebcam() {
        if (!isWebcamActive) {
            showError('Please start the webcam first');
            return;
        }
        
        // Capture frame from video
        const context = canvas.getContext('2d');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        context.drawImage(video, 0, 0);
        
        // Convert to base64
        const imageData = canvas.toDataURL('image/jpeg');
        
        // Show loading
        const resultDiv = document.getElementById('webcam-prediction-result');
        if (resultDiv) {
            resultDiv.innerHTML = '<div class="spinner"></div>';
        }
        
        fetch('/api/predict-webcam', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                image: imageData
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showError(data.error);
            } else {
                showWebcamPredictionResult(data.predicted_letter, data.confidence);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showError('Failed to predict from webcam');
        });
    }
    
    function showWebcamPredictionResult(letter, confidence) {
        const resultDiv = document.getElementById('webcam-prediction-result');
        if (resultDiv) {
            resultDiv.innerHTML = `
                <div class="prediction-result">
                    <div class="predicted-letter">${letter}</div>
                    <div class="confidence-score">Confidence: ${(confidence * 100).toFixed(1)}%</div>
                </div>
            `;
        }
    }
    
    function capturePhoto() {
        console.log('Capture photo called');
        
        if (!isWebcamActive) {
            showError('Veuillez d\'abord démarrer la webcam');
            return;
        }
        
        if (!video.videoWidth || !video.videoHeight) {
            showError('Veuillez attendre que la webcam soit prête');
            return;
        }
        
        try {
            console.log(`Capturing image: ${video.videoWidth}x${video.videoHeight}`);
            
            // Capture frame from video
            const context = canvas.getContext('2d');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            
            // Draw the current video frame to canvas
            context.drawImage(video, 0, 0, canvas.width, canvas.height);
            
            // Convert to base64
            const capturedImageData = canvas.toDataURL('image/jpeg', 0.8);
            console.log('Image captured, data length:', capturedImageData.length);
            
            // Display captured photo
            const capturedPhoto = document.getElementById('captured-photo');
            const capturedPhotoSection = document.getElementById('captured-photo-section');
            
            if (capturedPhoto && capturedPhotoSection) {
                capturedPhoto.src = capturedImageData;
                capturedPhotoSection.style.display = 'block';
                
                // Scroll to captured photo
                capturedPhotoSection.scrollIntoView({ behavior: 'smooth' });
                
                // Show success message
                showSuccess(`Photo capturée avec succès! Taille: ${canvas.width}x${canvas.height}`);
                
                // Store the image data globally for prediction
                window.capturedImageData = capturedImageData;
                
            } else {
                console.error('Elements not found:', { capturedPhoto, capturedPhotoSection });
                showError('Erreur: éléments de l\'interface non trouvés');
            }
            
        } catch (error) {
            console.error('Error capturing photo:', error);
            showError(`Erreur lors de la capture: ${error.message}`);
        }
    }

    function updateDebug() {
        if (!debugInfo) return;
        const info = {
            Navigateur: navigator.userAgent,
            HTTPS: location.protocol === 'https:' ? 'Oui' : 'Non',
            MediaDevices: navigator.mediaDevices ? 'Disponible' : 'Non disponible',
            getUserMedia: navigator.mediaDevices && navigator.mediaDevices.getUserMedia ? 'Disponible' : 'Non disponible',
            WebcamActive: isWebcamActive ? 'Oui' : 'Non',
            VideoReadyState: video.readyState,
            VideoWidth: video.videoWidth || 'N/A',
            VideoHeight: video.videoHeight || 'N/A',
            DeviceId: currentDeviceId || 'Auto',
            SecureContext: ensureSecureContext() ? 'Oui' : 'Non',
            PermissionCamera: lastPermissionState || 'Inconnu',
            DerniereErreur: (lastWebcamError && lastWebcamError.name) ? lastWebcamError.name : 'Aucune',
            MessageErreur: (lastWebcamError && (lastWebcamError.message || lastWebcamError.toString && lastWebcamError.toString())) || 'N/A'
        };
        debugInfo.textContent = Object.entries(info).map(([k, v]) => `${k}: ${v}`).join('\n');
    }

    // Initial debug fill
    updateDebug();
}

// Settings
function setupSettings() {
    const settingsForm = document.getElementById('settings-form');
    
    if (settingsForm) {
        settingsForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            
            fetch('/settings', {
                method: 'POST',
                body: formData
            })
            .then(response => {
                if (response.ok) {
                    showSuccess('Settings saved successfully!');
                    // Reload page to apply changes
                    setTimeout(() => window.location.reload(), 1000);
                } else {
                    showError('Failed to save settings');
                }
            })
            .catch(error => {
                console.error('Error:', error);
                showError('Failed to save settings');
            });
        });
    }
}

// Utility Functions
function showError(message) {
    showAlert(message, 'error');
}

function showSuccess(message) {
    showAlert(message, 'success');
}

function showAlert(message, type) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    
    // Insert at top of main content
    const mainContent = document.querySelector('.main-content');
    if (mainContent) {
        mainContent.insertBefore(alertDiv, mainContent.firstChild);
        
        // Remove after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.parentNode.removeChild(alertDiv);
            }
        }, 5000);
    }
}

// Initialize theme and language from localStorage
document.addEventListener('DOMContentLoaded', function() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
        document.documentElement.setAttribute('data-theme', savedTheme);
    }
    
    const savedLanguage = localStorage.getItem('language');
    if (savedLanguage) {
        document.documentElement.lang = savedLanguage;
    }
});
