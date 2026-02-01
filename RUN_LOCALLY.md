# How to Run This Project Locally on Mac

## Quick Start Commands

```bash
# 1. Navigate to project directory
cd /Users/akshat/Desktop/Coding/AI_PROJ/ezyZip1

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install/update dependencies (if needed)
pip install -r requirements.txt

# 4. Run the application
python app.py
```

## Detailed Steps

### Step 1: Open Terminal
- Press `Cmd + Space` and type "Terminal"
- Or go to Applications > Utilities > Terminal

### Step 2: Navigate to Project
```bash
cd /Users/akshat/Desktop/Coding/AI_PROJ/ezyZip1
```

### Step 3: Activate Virtual Environment
```bash
source venv/bin/activate
```
**Note:** You should see `(venv)` appear in your terminal prompt, indicating the virtual environment is active.

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```
This installs:
- Flask (web framework)
- joblib (for loading models)
- scikit-learn (machine learning)
- openai (for chatbot)
- google-generativeai (for AI features)
- Other required packages

### Step 5: (Optional) Configure API Keys
If you want the chatbot feature to work, create a `.env` file:

```bash
# Create .env file
touch .env

# Edit it (you can use nano, vim, or any text editor)
nano .env
```

Add these lines (replace with your actual keys):
```
OPENROUTER_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
```

**Note:** The app will work without these keys, but the chatbot feature may not function.

### Step 6: Run the Application
```bash
python app.py
```

You should see output like:
```
 * Running on http://0.0.0.0:5001
 * Debug mode: on
```

### Step 7: Access the Application
Open your web browser and navigate to:
```
http://localhost:5001
```

## Troubleshooting

### If you get "Module not found" error:
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### If port 5001 is already in use:
The app will try to use port 5001. If it's busy, you can:
1. Stop the existing process:
   ```bash
   lsof -ti:5001 | xargs kill
   ```
2. Or change the port in `app.py` (line 175)

### If model files are missing:
The required model files should already be in the directory:
- `ensemble_model.pkl`
- `medical_rf.pkl`

If they're missing, you may need to run:
```bash
python download_models.py
```

### To stop the server:
Press `Ctrl + C` in the terminal where the app is running.

## What You'll See

Once running, you can:
1. **Predict Diseases**: Select symptoms and get disease predictions
2. **Get Drug Recommendations**: See recommended medications for predicted diseases
3. **Chat with AI**: Ask questions about medications and health (if API keys are configured)
4. **Submit Feedback**: Provide feedback about the application

## System Requirements

- Python 3.8 or higher
- macOS (you're on macOS, so you're good!)
- Internet connection (for chatbot feature, if using API keys)

## Next Steps

After the app is running:
- Open `http://localhost:5001` in your browser
- Try selecting symptoms to test disease prediction
- Explore the drug recommendation feature
- Test the chatbot (if API keys are configured)

Enjoy using the Disease Prediction and Drug Recommendation System!
