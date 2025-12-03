# Heart Disease Predictor

An AI-powered web application for predicting the risk of heart disease based on medical attributes. Built with Django, Django REST Framework, and Scikit-Learn.

![Dashboard Preview](web/static/web/dashboard_preview.png)
*(Note: Add a screenshot of your dashboard here)*

## 🚀 Features

-   **AI Prediction**: Uses a Random Forest Classifier to assess heart disease risk.
-   **Interactive Dashboard**: Clean, modern UI for data entry and result visualization.
-   **Patient History**: Tracks past predictions and patient details.
-   **Model Retraining**: Ability to retrain the underlying ML model with new CSV data directly from the command line.
-   **Responsive Design**: Works seamlessly on desktop and mobile devices.

## 🛠️ Tech Stack

-   **Backend**: Django, Django REST Framework
-   **Machine Learning**: Scikit-Learn, Pandas, NumPy, Joblib
-   **Frontend**: HTML5, CSS3 (Custom Styling), JavaScript
-   **Database**: SQLite (Default) / Extensible to PostgreSQL

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/heart-disease-predictor.git
    cd heart-disease-predictor
    ```

2.  **Create and activate a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Start the Development Server:**
    ```bash
    python manage.py runserver
    ```

6.  **Access the App:**
    Open your browser and go to `http://127.0.0.1:8000/`

## 🧠 Model Retraining

You can retrain the machine learning model with your own dataset.

1.  Place your CSV file in the `data/` directory (e.g., `data/heart_disease.csv`).
2.  Run the training command:
    ```bash
    python manage.py train_model --file data/heart_disease.csv
    ```

**CSV Format:**
The CSV must contain the following columns:
`age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`, `target`

## 📄 License

This project is open-source and available under the MIT License.
