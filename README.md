# Diamond-Price-Estimation

## 📌 Project Overview

Diamond Price Estimation is a Machine Learning-based project that predicts the estimated price of a diamond using its characteristics and attributes.

The main objective of this project is to build and compare multiple Machine Learning regression models and develop a user-friendly interface where users can enter diamond details and get an estimated price.

## 🎯 Project Objectives

- Analyze and understand the diamond dataset using Exploratory Data Analysis (EDA).
- Perform data cleaning and preprocessing.
- Train and compare multiple Machine Learning regression models.
- Identify the best-performing model using evaluation metrics.
- Develop an interactive frontend for diamond price prediction.
- Provide understandable insights into the model's predictions.

## 🚀 Key Features

- **Diamond Price Prediction:** Predict estimated diamond prices based on input features.
- **Multiple ML Models:** Train and compare different regression algorithms.
- **Model Comparison:** Compare models using MAE, RMSE and R² score.
- **Data Visualization:** Display useful graphs and insights from the dataset.
- **Explain My Price:** Show which diamond features influence the prediction.
- **What-if Simulator:** Explore how changing diamond attributes affects the estimated price.
- **Smart Diamond Finder:** Find suitable diamond records within a selected budget using the available dataset.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Streamlit | Frontend development |
| Plotly | Interactive visualizations |
| Git & GitHub | Version control and collaboration |
| Jupyter Notebook | EDA and experimentation |

## 🤖 Machine Learning Models

The project will experiment with multiple regression algorithms, including:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor
5. Support Vector Regression (SVR)

The final best-performing model will be selected based on evaluation results.

## 📊 Model Evaluation Metrics

The models will be evaluated using:

- **MAE (Mean Absolute Error):** Measures the average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Measures prediction error while penalizing larger errors.
- **R² Score:** Measures how well the model explains the variation in diamond prices.

## 📁 Project Structure

```text
Diamond-Price-Intelligence/
│
├── data/
│   ├── train.csv
│   ├── validation.csv
│   └── test_inputs.csv
│
├── notebooks/
│   └── eda.ipynb
│
├── src/
│   ├── preprocessing.ipynb
│   ├── ml_model.ipynb
│   └── evaluate.ipynb
│
├── models/
│
├── app/
│   └── Home.py
│
├── tests/
│
├── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: The project structure may be updated as development progresses.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sakshiprajapati53-ctrl/Diamond-Price-Estimation
```

### 2. Navigate to the Project Folder

```bash
cd Diamond-Price-Intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app/Home.py
```

*The application command will be applicable once the Streamlit frontend is implemented.*

## 👥 Team Members and Responsibilities

| Member | Responsibility |
|---|---|
| Member 1 | Data Analysis, EDA and Data Preprocessing |
| Member 2 | Machine Learning Model Development and Evaluation |
| Member 3 | Frontend Development and Project Integration, Deployment |

## 🔄 GitHub Collaboration Workflow

We use Git and GitHub for collaborative development.

1. Clone the shared repository.
2. Create an individual working branch.
3. Work on assigned tasks.
4. Commit and push changes to the respective branch.
5. Create a Pull Request.
6. Review and merge approved changes into the main branch.

Example branch names:

- `member1-feature/data-eda`
- `member2-feature/ml-model`
- `member3-feature/frontend`

## 📈 Expected Outcome

The expected outcome is an interactive Diamond Price Estimation application that uses Machine Learning regression models to estimate diamond prices, compare model performance and provide useful insights into diamond attributes.

## ⚠️ Disclaimer

The predicted price is a machine learning-based estimate derived from the available dataset. It should not be considered a guaranteed market price or professional diamond valuation.

## 📌 Project Status

🚧 Currently under development.