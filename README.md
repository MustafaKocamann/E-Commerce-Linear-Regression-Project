<div align="center">
  
# 🛍️ Ecommerce Customer Value Prediction
**An Advanced OLS Linear Regression Implementation**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=flat&logo=Matplotlib&logoColor=black)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-blue.svg)](https://seaborn.pydata.org/)
[![SciPy](https://img.shields.io/badge/SciPy-%230C55A5.svg?style=flat&logo=scipy&logoColor=white)](https://scipy.org/)

---
</div>

## 📖 Project Overview

Understanding the fundamental drivers behind customer expenditure is critical for optimizing resource allocation in e-commerce platforms. This project develops a predictive model to forecast **"Yearly Amount Spent"** by users, leveraging behavioral engagement metrics across digital touchpoints (app vs. website).

The core objective is to identify whether the enterprise should focus its engineering and marketing efforts on the mobile app experience or the web platform, driven by empirical evidence derived through **Ordinary Least Squares (OLS) Linear Regression**.

---

## ➗ Mathematical Intuition

The theoretical foundation of this implementation relies on multiple linear regression, modeling the relationship between the dependent variable (Yearly Amount Spent) and multiple independent variables (engagement metrics).

The model is defined by the following equation:

$$y = \beta_0 + \beta_1 x_1 + \dots + \beta_n x_n + \epsilon$$

Where:
- $y$: Predicted Yearly Amount Spent
- $\beta_0$: Intercept
- $\beta_i$: Coefficients quantifying the partial effect of each feature
- $x_i$: Independent feature metrics
- $\epsilon$: Irreducible error term

---

## 📊 Exploratory Data Analysis (EDA)

Comprehensive exploratory data analysis was conducted to uncover feature distributions and collinearity. Key steps included:
- **Pairplots**: Generated to visualize pairwise relationships and identify linear separability.
- **Correlation Matrices**: Used to quantify the strength of linear associations between continuous variables.

> [!IMPORTANT]
> **Key Insight:** The EDA unequivocally highlights **'Length of Membership'** as the most highly correlated predictor with Yearly Amount Spent, dominating short-term session metrics like Time on App or Time on Website.

---

## ⚙️ Model Performance

The predictive algorithm was evaluated using standard regression error metrics. The results reflect the model's accuracy and validity over the test distribution.

| Evaluation Metric | Definition | Value | 
| :--- | :--- | :--- |
| **MAE** | Mean Absolute Error | *To be computed by model* |
| **MSE** | Mean Squared Error | *To be computed by model* |
| **RMSE** | Root Mean Squared Error | *To be computed by model* |

*(Note: The metric values will be populated based on the output from the final evaluation script).*

---

## 🔬 Residual Analysis

A crucial assumption of OLS Linear Regression is that the residuals (prediction errors) are normally distributed. This validates that the model has captured all systematic variance, leaving only white noise.

- **Normality Check**: We utilized a Q-Q (Quantile-Quantile) plot and a distribution plot (histogram with KDE) of the residuals. 
- **Conclusion**: A normal distribution of residuals around zero confirms the model's structural validity and ensures our coefficient estimates correspond accurately to the true population parameters.

---

## 🚀 Usage

### Requirements
Ensure you have the required dependencies installed in your environment:
```bash
pip install pandas scikit-learn seaborn matplotlib scipy
```

### Execution
1. Clone the repository:
```bash
git clone https://github.com/MustafaKocamann/E-Commerce-Linear-Regression-Project.git
cd E-Commerce-Linear-Regression-Project
```
2. Run the Jupyter Notebook to train the model and generate analytic plots:
```bash
jupyter notebook project.ipynb
```
