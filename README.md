# ezyZip Health | AI-Powered Medical Analysis

ezyZip Health is a modern web application designed to provide intelligent disease prediction and tailored drug recommendations. It features a sleek glassmorphism UI/UX, an integrated AI chatbot, and a robust backend powered by machine learning.

## 🚀 Features

- **Neural Diagnosis**: Analyze multiple symptoms simultaneously to receive high-confidence disease predictions.
- **Smart Recommendations**: Get personalized medication suggestions based on identified conditions.
- **AI Medical Assistant**: Chat with an advanced AI to ask detailed health inquiries or medication protocols.
- **Premium UI/UX**: Professional design system with native dark mode support and micro-animations.
- **Privacy First**: Local analysis with no data persistence for user safety.

## 📂 Project Structure

```text
.
├── app.py                # Flask Backend & Routing
├── run.py                # Zero-Config Startup Script
├── download_models.py     # ML Model Downloader
├── requirements.txt      # Python Dependencies
├── static/
│   └── css/
│       └── main.css      # Core Design System
├── templates/
│   ├── index.html        # Smart Health Analysis Home
│   ├── recommendations.html # Analysis Results
│   └── chat.html         # AI Health Assistant
└── .env                  # API Key Configuration (Local Only)
```

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- Git

### 2. Installation
Clone the repository and install the dependencies:
```bash
git clone https://github.com/Akshat5249/aihealthcareassist.git
cd aihealthcareassist
pip install -r requirements.txt
```

### 3. Setup Models
The machine learning models are large and excluded from the repository. Download them using the provided script:
```bash
python download_models.py
```

### 4. Configuration
Create a `.env` file in the root directory and add your API keys:
```env
OPENROUTER_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
```

## 🏃 Running the Application

We provide a custom runner that automatically handles port conflicts and ensures a clean startup.

```bash
python run.py
```

The application will be accessible at `http://127.0.0.1:5002`.

## 🧪 Technologies

- **Backend**: Flask (Python)
- **Machine Learning**: Scikit-Learn, Joblib
- **Frontend**: Vanilla CSS (Glassmorphism), Bootstrap 5, FontAwesome 6
- **AI Integration**: OpenRouter API, Google Generative AI

---
*Developed by Akshat*