# ASL Learning Web Application

A comprehensive, responsive web application for learning American Sign Language (ASL) built with Python Flask. The application features a modern, blue-themed design with full responsiveness for both desktop and mobile devices.

## Features

### 🔐 User Authentication
- Secure user registration and login system
- Session management with Flask sessions
- Password hashing for security

### 📚 Learning Modules
- **Education Section**: Interactive ASL alphabet learning with clickable letter cards
- **Quiz System**: Multiple-choice quiz to test ASL knowledge
- **Image Prediction**: Upload ASL sign images for AI-powered letter prediction
- **Webcam Prediction**: Real-time ASL sign recognition using webcam

### 🎨 User Experience
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Theme Switching**: Light and dark mode support
- **Language Support**: English and French language switching
- **Modern UI**: Clean, professional design with blue color scheme

### ⚙️ Settings & Customization
- User preferences management
- Language switching (English/French)
- Theme switching (Light/Dark mode)
- User profile information

## Technology Stack

- **Backend**: Python 3.8+, Flask 2.3.3
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with CSS Grid and Flexbox
- **Icons**: Font Awesome 6.0
- **Fonts**: Google Fonts (Inter)

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project files**
   ```bash
   # If using git
   git clone <repository-url>
   cd asl-learning-app
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - Register a new account or use existing credentials

## Project Structure

```
asl-learning-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── landing.html      # Landing page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── main_layout.html  # Main app layout
│   ├── home.html         # Dashboard/home page
│   ├── education.html    # ASL alphabet learning
│   ├── quiz.html         # Quiz interface
│   ├── prediction_image.html  # Image prediction
│   ├── prediction_webcam.html # Webcam prediction
│   └── settings.html     # User settings
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   ├── js/
│   │   └── main.js       # JavaScript functionality
│   ├── images/           # ASL alphabet images
│   └── uploads/          # User uploaded files
└── asl_learning.db       # SQLite database (created automatically)
```

## Usage Guide

### Getting Started
1. **Registration**: Create a new account on the landing page
2. **Login**: Access your account with your credentials
3. **Navigation**: Use the sidebar to navigate between different sections

### Learning ASL
1. **Education**: Click on any letter in the alphabet grid to learn its ASL sign
2. **Quiz**: Test your knowledge with interactive multiple-choice questions
3. **Practice**: Use the prediction features to practice and verify your signs

### Settings
1. **Language**: Switch between English and French
2. **Theme**: Toggle between light and dark mode
3. **Account**: View your account information

## API Endpoints

### Authentication
- `GET /` - Landing page
- `GET/POST /login` - User login
- `GET/POST /register` - User registration
- `GET /logout` - User logout

### Main Application
- `GET /home` - Dashboard
- `GET /education` - ASL alphabet learning
- `GET /quiz` - Quiz interface
- `GET /prediction-image` - Image prediction
- `GET /prediction-webcam` - Webcam prediction
- `GET/POST /settings` - User settings

### API Routes
- `POST /api/predict-image` - Predict ASL letter from uploaded image
- `POST /api/predict-webcam` - Predict ASL letter from webcam feed
- `GET /api/quiz-questions` - Get random quiz questions
- `POST /api/save-quiz-score` - Save quiz results

## Customization

### Adding ASL Images
1. Add ASL alphabet images to `static/images/`
2. Name them as `asl_a.jpg`, `asl_b.jpg`, etc.
3. Recommended size: 200x200 pixels
4. Supported formats: JPG, PNG

### Styling
- Modify `static/css/style.css` for custom styling
- CSS variables are used for easy theme customization
- Responsive breakpoints are defined for mobile optimization

### Translations
- Add new languages by extending the `TRANSLATIONS` dictionary in `app.py`
- Update the language selector in settings template

## Machine Learning Integration

The application now includes full integration with the trained ASL model `milleur_model_nadam.h5`. The ML model provides real predictions for:

1. **Image Prediction**: Upload ASL sign images and get accurate letter predictions
2. **Webcam Prediction**: Real-time ASL sign recognition from webcam feed
3. **Model Features**: 
   - Supports 26 ASL letters (A-Z)
   - Processes 64x64 grayscale images
   - Returns confidence scores for predictions
   - Handles various image formats (JPG, PNG, etc.)

### Model Requirements
- TensorFlow 2.13.0
- Keras 2.13.1
- Input: 64x64 grayscale images
- Output: 26 classes (A-Z) with confidence scores

## Security Considerations

- Passwords are hashed using Werkzeug's security functions
- File uploads are restricted to image formats
- Session management is handled securely by Flask
- Input validation is implemented for forms

## Browser Compatibility

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions, please create an issue in the project repository.

---

**Note**: This application is designed for educational purposes. For production use, consider implementing additional security measures, error handling, and performance optimizations.
