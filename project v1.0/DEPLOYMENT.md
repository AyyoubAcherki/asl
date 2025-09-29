# ASL Learning App - Deployment Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

**Note**: The application now requires TensorFlow and Keras for ML predictions. Make sure you have sufficient system resources for the ML model.

### 2. Run the Application
```bash
python run.py
```

### 3. Access the Application
Open your browser and navigate to: `http://localhost:5000`

## Features Overview

### ✅ Completed Features

1. **User Authentication System**
   - User registration and login
   - Secure password hashing
   - Session management

2. **Responsive Design**
   - Mobile-first approach
   - Desktop and tablet optimized
   - Blue-themed professional design

3. **ASL Learning Modules**
   - Interactive alphabet learning (A-Z)
   - Clickable letter cards with descriptions
   - Placeholder images for all letters

4. **Quiz System**
   - 5 random questions per quiz
   - Multiple choice answers
   - Score tracking and results display

5. **Image Prediction**
   - File upload with drag & drop
   - Image preview functionality
   - API endpoint for ML model integration

6. **Webcam Prediction**
   - Real-time webcam access
   - Frame capture and processing
   - API endpoint for real-time predictions

7. **Settings & Customization**
   - Language switching (English/French)
   - Theme switching (Light/Dark mode)
   - User preferences management

8. **Database Integration**
   - SQLite database with SQLAlchemy
   - User management
   - Quiz score tracking

## File Structure

```
asl-learning-app/
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── run.py                          # Startup script
├── generate_placeholder_images.py  # Image generation script
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── DEPLOYMENT.md                   # This file
├── templates/                      # HTML templates
│   ├── base.html
│   ├── landing.html
│   ├── login.html
│   ├── register.html
│   ├── main_layout.html
│   ├── home.html
│   ├── education.html
│   ├── quiz.html
│   ├── prediction_image.html
│   ├── prediction_webcam.html
│   └── settings.html
└── static/                         # Static files
    ├── css/
    │   └── style.css               # Main stylesheet
    ├── js/
    │   └── main.js                 # JavaScript functionality
    ├── images/                     # ASL alphabet images
    │   ├── asl_a.jpg - asl_z.jpg  # Generated placeholder images
    └── uploads/                    # User uploaded files
```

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

## Machine Learning Integration

The application now includes full integration with the trained ASL model `milleur_model_nadam.h5`:

### Model Features
- **Real Predictions**: No more placeholder predictions
- **Image Processing**: Automatic preprocessing (resize to 64x64, grayscale, normalization)
- **Confidence Scores**: Returns prediction confidence for each result
- **Multiple Input Types**: Supports file uploads and webcam base64 images

### Model Integration
The model is automatically loaded at startup and used for:
- `/api/predict-image` - File upload predictions
- `/api/predict-webcam` - Real-time webcam predictions

### Model Requirements
- Input: 64x64 grayscale images
- Output: 26 classes (A-Z) with confidence scores
- Framework: TensorFlow/Keras

## Customization

### Adding Real ASL Images
1. Replace placeholder images in `static/images/`
2. Name them as `asl_a.jpg`, `asl_b.jpg`, etc.
3. Recommended size: 200x200 pixels
4. Supported formats: JPG, PNG

### Styling
- Modify `static/css/style.css` for custom styling
- CSS variables are used for easy theme customization
- Responsive breakpoints are defined for mobile optimization

### Adding Languages
1. Extend the `TRANSLATIONS` dictionary in `app.py`
2. Add new language option to settings template
3. Update language selector

## Production Deployment

### Environment Variables
Set these environment variables for production:
```bash
export SECRET_KEY="your-production-secret-key"
export DATABASE_URL="your-production-database-url"
export FLASK_ENV="production"
```

### Security Considerations
- Change the default SECRET_KEY
- Use a production database (PostgreSQL recommended)
- Enable HTTPS
- Implement rate limiting
- Add input validation and sanitization

### Performance Optimization
- Use a production WSGI server (Gunicorn, uWSGI)
- Implement caching (Redis, Memcached)
- Optimize static file serving
- Use a CDN for static assets

## Browser Support

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## Troubleshooting

### Common Issues

1. **Database not created**
   - Run `python run.py` to initialize the database
   - Check file permissions

2. **Images not loading**
   - Run `python generate_placeholder_images.py`
   - Check file paths and permissions

3. **Webcam not working**
   - Ensure browser permissions are granted
   - Check HTTPS requirement for webcam access

4. **Styling issues**
   - Clear browser cache
   - Check CSS file paths
   - Verify Font Awesome CDN access

## Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review the code comments for implementation details
3. Create an issue in the project repository

---

**Ready to deploy!** 🚀

The application is fully functional and ready for use. Simply run `python run.py` and start learning ASL!
