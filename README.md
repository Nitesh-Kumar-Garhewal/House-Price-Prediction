# 🏠 House Price Prediction

Machine Learning project that predicts house prices using a Random Forest Regression model.


## 🚀 Features

- Data preprocessing and cleaning
- Missing value handling
- Feature engineering
- Random Forest Regression model
- Streamlit web application for real-time predictions


## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn
- Joblib


## 🔄 Workflow

Dataset Collection  
↓  
Data Cleaning & Preprocessing  
↓  
Feature Engineering  
↓  
Model Training  
↓  
Random Forest Regressor  
↓  
Model Evaluation  
↓  
Streamlit Deployment

## 📊 Model Performance

- **Model:** Random Forest Regressor
- **Evaluation Metric:** Mean Absolute Error (MAE)
- **Score:** ≈ 17,574


## 📂 Project Structure

```text
House-Price-Predictions/
│
├── data/
│   ├── train.csv
│   └── test.csv
│
├── models/
│   └── house_price_model.pkl
│
├── notebooks/
│   └── house_price_prediction.ipynb
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```


## ▶️ Run Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```


## 🎯 Output

Predicts the estimated house price based on the input features provided by the user.
