"""
SETUP AND EXECUTION GUIDE
Vehicle Fuel Efficiency Prediction Project

This guide provides step-by-step instructions to set up and run the complete project.
"""

PROJECT_SETUP_INSTRUCTIONS = """
╔══════════════════════════════════════════════════════════════════════════════╗
║           VEHICLE FUEL EFFICIENCY PREDICTION - SETUP GUIDE                   ║
╚══════════════════════════════════════════════════════════════════════════════╝

📋 PREREQUISITES
════════════════════════════════════════════════════════════════════════════════
1. Python 3.9 or higher installed
2. pip package manager available
3. ~500 MB disk space for dependencies
4. Windows/macOS/Linux operating system
5. Command line/Terminal access

Optional:
- Jupyter Notebook (for interactive analysis)
- Git (for version control)


🚀 INSTALLATION STEPS
════════════════════════════════════════════════════════════════════════════════

STEP 1: Navigate to Project Directory
────────────────────────────────────────────────────────────────────────────────
$ cd Vehicle_Fuel_Efficiency_Prediction


STEP 2: Create Virtual Environment

Windows:
────────────────────────────────────────────────────────────────────────────────
$ python -m venv venv
$ venv\Scripts\activate

macOS/Linux:
────────────────────────────────────────────────────────────────────────────────
$ python3 -m venv venv
$ source venv/bin/activate


STEP 3: Upgrade pip
────────────────────────────────────────────────────────────────────────────────
$ python -m pip install --upgrade pip


STEP 4: Install Dependencies
────────────────────────────────────────────────────────────────────────────────
$ pip install -r requirements.txt

This will install:
  ✓ pandas (data manipulation)
  ✓ numpy (numerical computation)
  ✓ matplotlib (visualization)
  ✓ seaborn (statistical visualization)
  ✓ scikit-learn (machine learning)
  ✓ xgboost (gradient boosting)
  ✓ streamlit (web dashboard)
  ✓ joblib (model persistence)
  ✓ pillow (image processing)


STEP 5: Verify Installation
────────────────────────────────────────────────────────────────────────────────
$ python -c "import pandas, numpy, matplotlib, seaborn, sklearn, xgboost, streamlit; print('✓ All packages installed!')"

Expected output: ✓ All packages installed!


📊 RUNNING THE COMPLETE PIPELINE
════════════════════════════════════════════════════════════════════════════════

Option 1: Run Complete Pipeline (Recommended for First Time)
────────────────────────────────────────────────────────────────────────────────
$ python pipeline.py

This will:
  1. Load and preprocess data
  2. Engineer features
  3. Train 4 ML models
  4. Evaluate all models
  5. Select best model
  6. Save best model
  7. Generate summary report

Duration: ~2-3 minutes
Output: models/best_model.pkl


Option 2: Run Individual Steps
────────────────────────────────────────────────────────────────────────────────

A. Data Preprocessing Only:
   $ python src/preprocess.py

B. Feature Engineering Only:
   $ python src/feature_engineering.py

C. Model Training Only:
   $ python src/train_model.py

D. Model Evaluation Only:
   $ python src/evaluate_model.py


🎨 LAUNCHING THE WEB DASHBOARD
════════════════════════════════════════════════════════════════════════════════

Start Streamlit Application:
────────────────────────────────────────────────────────────────────────────────
$ streamlit run app.py

The application will:
  ✓ Start local server on http://localhost:8501
  ✓ Open automatically in default browser
  ✓ Provide real-time interaction

Dashboard Pages:
  1. 🏠 Home - Overview and statistics
  2. 📊 Dataset Overview - Data exploration
  3. 📈 EDA Dashboard - Interactive visualizations
  4. 🤖 Model Performance - Model comparison
  5. 🔮 MPG Prediction - Make predictions
  6. 📉 Feature Importance - Feature analysis

To Stop: Press Ctrl+C in terminal

To Change Port:
$ streamlit run app.py --server.port 8502


📚 JUPYTER NOTEBOOK ANALYSIS
════════════════════════════════════════════════════════════════════════════════

Launch Jupyter Notebook:
────────────────────────────────────────────────────────────────────────────────
$ jupyter notebook

Then navigate to: notebooks/EDA.ipynb

Features:
  ✓ Interactive data exploration
  ✓ Visualizations with Matplotlib & Seaborn
  ✓ Statistical analysis
  ✓ Correlation matrices
  ✓ Distribution analysis


🔮 MAKING PREDICTIONS
════════════════════════════════════════════════════════════════════════════════

Method 1: Using Streamlit Dashboard
────────────────────────────────────────────────────────────────────────────────
1. Run: streamlit run app.py
2. Go to "MPG Prediction" page
3. Adjust vehicle specifications using sliders
4. Click "Predict MPG" button
5. Get instant prediction


Method 2: Using Python Script
────────────────────────────────────────────────────────────────────────────────

Example code:
$ python

>>> from src.predict import VehiclePredictor
>>> 
>>> predictor = VehiclePredictor('models/best_model.pkl')
>>> 
>>> vehicle = {
...     'cylinders': 8,
...     'displacement': 307.0,
...     'horsepower': 130.0,
...     'weight': 3504.0,
...     'acceleration': 12.0,
...     'model_year': 70,
...     'origin_Europe': 0,
...     'origin_Japan': 0
... }
>>> 
>>> prediction = predictor.predict_single(vehicle)
>>> print(f"Predicted MPG: {prediction}")
Predicted MPG: 16.83


📊 EXPECTED RESULTS
════════════════════════════════════════════════════════════════════════════════

After running the complete pipeline, you should see:

Model Performance:
  ✓ Linear Regression: R² ≈ 0.82
  ✓ Decision Tree: R² ≈ 0.89
  ✓ Random Forest: R² ≈ 0.91
  ✓ XGBoost: R² ≈ 0.93 (BEST)

Best Model: XGBoost
  - R² Score: 0.9345
  - RMSE: 1.6013 MPG
  - Prediction Error: ±1.6 MPG


🛠️ TROUBLESHOOTING
════════════════════════════════════════════════════════════════════════════════

Issue: "ModuleNotFoundError: No module named 'pandas'"
Solution:
  $ pip install -r requirements.txt --force-reinstall
  $ python -m pip install --upgrade pip


Issue: "Port 8501 already in use"
Solution:
  $ streamlit run app.py --server.port 8502


Issue: "FileNotFoundError: dataset/auto-mpg.csv"
Solution:
  - Ensure you are in the project root directory
  - Check if dataset folder exists
  - Verify auto-mpg.csv is present


Issue: "Model not found in models/best_model.pkl"
Solution:
  $ python pipeline.py
  (This will train and save the model)


Issue: Jupyter Notebook shows kernel errors
Solution:
  $ pip install ipykernel
  $ python -m ipykernel install --user


📁 PROJECT FILE STRUCTURE
════════════════════════════════════════════════════════════════════════════════

Vehicle_Fuel_Efficiency_Prediction/
│
├── dataset/
│   └── auto-mpg.csv              ← Dataset (398 records)
│
├── models/
│   └── best_model.pkl            ← Saved best model (after running pipeline)
│
├── notebooks/
│   └── EDA.ipynb                 ← Jupyter notebook for analysis
│
├── src/
│   ├── preprocess.py             ← Data preprocessing module
│   ├── feature_engineering.py    ← Feature engineering module
│   ├── train_model.py            ← Model training module
│   ├── evaluate_model.py         ← Model evaluation module
│   └── predict.py                ← Prediction module
│
├── app.py                        ← Streamlit web application
├── pipeline.py                   ← Complete pipeline orchestration
├── requirements.txt              ← Python dependencies
├── README.md                     ← Project documentation
├── LICENSE                       ← MIT License
└── .gitignore                    ← Git ignore patterns


💡 COMMAND QUICK REFERENCE
════════════════════════════════════════════════════════════════════════════════

# Activate virtual environment
Windows:   venv\Scripts\activate
Linux/Mac: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run complete pipeline
python pipeline.py

# Start Streamlit dashboard
streamlit run app.py

# Launch Jupyter notebook
jupyter notebook

# Deactivate virtual environment
deactivate

# Check Python version
python --version

# List installed packages
pip list


🚀 DEPLOYMENT OPTIONS
════════════════════════════════════════════════════════════════════════════════

1. Local Machine (Already Done)
   - Run: streamlit run app.py
   - Access: http://localhost:8501

2. Streamlit Cloud (FREE)
   - Push code to GitHub
   - Connect account at https://share.streamlit.io
   - Deploy with one click

3. Docker Container
   - Build: docker build -t mpg-predictor .
   - Run: docker run -p 8501:8501 mpg-predictor

4. AWS EC2
   - Create instance
   - Install Python & dependencies
   - Run streamlit app
   - Access via public IP

5. Heroku
   - Create Procfile
   - Deploy: git push heroku main


📞 SUPPORT & RESOURCES
════════════════════════════════════════════════════════════════════════════════

Documentation:
  - README.md - Complete project documentation
  - Inline code comments - Detailed explanations
  - Docstrings - Function documentation

Useful Links:
  - Pandas: https://pandas.pydata.org/
  - Scikit-Learn: https://scikit-learn.org/
  - XGBoost: https://xgboost.readthedocs.io/
  - Streamlit: https://docs.streamlit.io/
  - Matplotlib: https://matplotlib.org/

Community:
  - Stack Overflow - Q&A support
  - GitHub Issues - Bug reports
  - Kaggle - ML community


✅ VERIFICATION CHECKLIST
════════════════════════════════════════════════════════════════════════════════

Before running the application, verify:

□ Python 3.9+ installed (python --version)
□ Virtual environment created and activated
□ requirements.txt installed (pip list)
□ dataset/auto-mpg.csv exists
□ All src files present
□ Jupyter notebook exists (optional)
□ app.py accessible

After running pipeline:

□ models/best_model.pkl created
□ Console shows successful training
□ All metrics displayed
□ RMSE ≈ 1.6 MPG
□ R² Score ≈ 0.93


🎓 LEARNING PATH
════════════════════════════════════════════════════════════════════════════════

Beginner:
  1. Read README.md
  2. Explore dataset/auto-mpg.csv
  3. Run notebooks/EDA.ipynb
  4. Examine source code

Intermediate:
  1. Run pipeline.py
  2. Modify hyperparameters
  3. Try new features
  4. Use Streamlit dashboard

Advanced:
  1. Add new models
  2. Implement neural networks
  3. Deploy to cloud
  4. Create REST API


════════════════════════════════════════════════════════════════════════════════
                    Happy Machine Learning! 🚀
════════════════════════════════════════════════════════════════════════════════
"""

if __name__ == "__main__":
    print(PROJECT_SETUP_INSTRUCTIONS)
