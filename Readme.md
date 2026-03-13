# Personal Finance ML Project with Django

## Overview
The Personal Finance ML Project is a web-based application designed to predict credit scores based on user-provided financial data. It combines the power of Django for the backend and a machine learning model for predictions. The project includes exploratory data analysis (EDA) and model training notebooks to ensure transparency and reproducibility.

## Features
- **Credit Score Prediction**: Users can input their financial details to receive a predicted credit score.
- **Interactive Web Interface**: Built with Django, the application provides a user-friendly interface for data input and result visualization.
- **Machine Learning Integration**: A pre-trained machine learning model is used for predictions.
- **Data Analysis Notebooks**: Includes Jupyter notebooks for EDA and model training.

## Project Structure
```
├── data/
│   └── personal_finance.csv
├── ML_notebook/
│   ├── EDA_notebook.ipynb
│   ├── train_ml.ipynb
│   └── models/
├── personal_finance_django/
│   ├── db.sqlite3
│   ├── manage.py
│   ├── ml_app/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   └── templates/
│       ├── home.html
│       ├── index.html
│       ├── about.html
│       └── predict.html
└── Readme.md
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Django 4.0+
- Required Python packages (pip install `requirements.txt`)

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd Personal Finance ML Project with Django
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```
6. Open the application in your browser at `http://127.0.0.1:8000/`.

## Usage
1. Navigate to the home page.
2. Explore the dashboard and learn more about the project on the About page.
3. Use the prediction form to input financial details and receive a credit score prediction.

## Machine Learning Details
- **Model**: Random Forest Regressor
- **Training Data**: `personal_finance.csv`
- **Training Notebook**: `ML_notebook/train_ml.ipynb`
- **Prediction Pipeline**: Preprocessor and model saved as `final_credit_score_model.pkl`

## Contributing
Contributions are welcome! Please fork the repository and create a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments
- Django Documentation
- Scikit-learn for Machine Learning
- Matplotlib and Pandas for Data Analysis

# Subscribe & like

If you found this project helpful, please consider subscribing to my channel and liking the repository!

### watch the more videos on data science & AI

[CODE WITH BHUTTA G](https://www.youtube.com/@CODEWITHBHUTTAG)
