# 💎 Diamond Price Estimation

**MITS SIP 2026 | Supervised Machine Learning Project**

## 📌 Project Overview

Diamond Price Estimation is a supervised machine learning project that predicts the estimated price of diamonds in USD based on their physical characteristics and quality attributes.

The project explores how different diamond features influence prices and compares a Carat-only Linear Regression model with multiple regression algorithms using all available features.

## 🎯 Project Objectives

- Perform Exploratory Data Analysis (EDA).
- Understand relationships between diamond features and prices.
- Perform data cleaning and preprocessing.
- Build a Carat-only Linear Regression baseline model.
- Train and evaluate multiple regression algorithms.
- Compare models using MAE, RMSE and R² Score.
- Identify the best-performing full-feature model.
- Save the final trained model using Joblib.
- Generate price predictions for unseen test data.

## 📂 Dataset Description

The project uses the Diamonds benchmark dataset.

**Target Variable:** `price`

**Input Features:**

| Feature | Description |
|---|---|
| carat | Weight of the diamond |
| cut | Quality of diamond cut |
| color | Diamond color grade |
| clarity | Diamond clarity grade |
| depth | Total depth percentage |
| table | Width of the diamond's top relative to its widest point |
| x | Length in mm |
| y | Width in mm |
| z | Depth in mm |

The `sample_id` column is used only for identifying test records and is not used as a model feature.

## 🧹 Data Preprocessing

The preprocessing workflow includes:

- Checking missing values.
- Checking duplicate records.
- Separating numerical and categorical features.
- Scaling numerical features using StandardScaler.
- Encoding categorical features using OneHotEncoder.
- Preparing training and validation datasets.

A Scikit-learn preprocessing pipeline is used to apply transformations consistently.

## 🤖 Machine Learning Algorithms

The following regression algorithms are implemented:

1. Linear Regression
2. Random Forest Regressor
3. Decision Tree Regressor
4. Support Vector Regression (SVR)
5. Gradient Boosting Regressor

A Carat-only Linear Regression model is also trained as a baseline for comparison.

## 📊 Model Evaluation

Models are evaluated using:

- **MAE (Mean Absolute Error):** Measures average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Penalizes larger prediction errors.
- **R² Score:** Measures how well the model explains the variation in diamond prices.

The best full-feature model is selected based on validation performance.

## 🏆 Final Model

Random Forest Regressor was the best-performing full-feature model in the recorded validation results.

The final trained model is saved using Joblib, including its preprocessing steps.

**Saved Model:** `diamond_price_model.joblib`

## 🗂️ Project Structure

```text
Diamond-Price-Estimation/
│
├── data/
│   ├── train.csv
│   ├── validation.csv
│   ├── test_inputs.csv
│   ├── model_comparison_results.csv
│   └── test_predictions.csv
│
├── source/
│   ├── eda.ipynb
│   ├── data_preprocessing.ipynb
│   ├── ml_model.ipynb
│   └── ml_model_comparision.ipynb
│
├── models/
│   └── diamond_price_model.joblib
│
├── test_inputs.ipynb
├── README.md
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/sakshiprajapati53-ctrl/Diamond-Price-Estimation.git
```

Move into the project directory:

```bash
cd Diamond-Price-Estimation
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn joblib jupyter
```

## 🚀 Project Execution

1. Run the EDA notebook to understand the dataset.
2. Run the data preprocessing notebook.
3. Run `ml_model.ipynb` to train and evaluate regression models.
4. Run `ml_model_comparision.ipynb` to compare model performance.
5. Save the selected final model using Joblib.
6. Run the test notebook to load the saved model and predict diamond prices.
7. Predictions are saved in `data/test_predictions.csv`.

## 📈 Prediction Output

The final prediction file contains:

| Column | Description |
|---|---|
| sample_id | Unique test record identifier |
| predicted_price | Estimated diamond price in USD |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook
- Git and GitHub

## 👥 Project Information

**Program:** MITS SIP 2026

**Project:** Diamond Price Estimation

**Domain:** Supervised Machine Learning / Regression

## 📝 Conclusion

This project demonstrates how supervised machine learning regression algorithms can estimate diamond prices using physical and quality-related features.

It also evaluates whether using multiple diamond attributes improves prediction performance compared with a model based only on carat weight.