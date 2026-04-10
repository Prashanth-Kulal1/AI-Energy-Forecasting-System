# ⚡ AI-Powered Energy Consumption Forecasting System

## 📌 Overview

This project uses Machine Learning to predict future electricity consumption based on historical energy usage data. It simulates how real-world energy companies forecast demand to optimize power generation and reduce operational costs.

---

## ❗ Problem Statement

Energy demand fluctuates over time due to:

* Daily usage patterns
* Seasonal changes
* Human activity

Without forecasting:

* ❌ Power shortages (blackouts)
* ❌ Energy wastage
* ❌ High operational costs

---

## 💡 Solution

This project builds a **time-series forecasting system** using Machine Learning to:

* Predict future energy consumption
* Identify usage patterns
* Help optimize energy distribution

---

## 🏭 Industry Relevance

Used in:

* ⚡ Power grid management
* 🏙 Smart cities
* 🏭 Manufacturing plants
* 🖥 Data centers
* 🌱 Renewable energy planning

---

## 🛠 Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn

---

## 📊 Dataset

* Source: PJM Energy Dataset (Kaggle)
* File: `AEP_hourly.csv`
* Features:

  * `Datetime` → timestamp
  * `AEP_MW` → energy consumption

---

## ⚙️ Project Workflow

1. Data Loading
2. Data Preprocessing
3. Feature Engineering

   * Hour, Day, Month
   * Lag features
4. Model Training (Random Forest)
5. Prediction
6. Evaluation (RMSE, R²)
7. Visualization

---

## 📈 Model Performance

* ✅ R² Score: ~0.99 (Very High Accuracy)
* ✅ RMSE: ~188

---

## 📉 Output

### 1. Prediction File

```bash
outputs/predictions.csv
```

Contains:

* Actual values
* Predicted values

---

### 2. Visualization


#### Full Data View

![Full Graph](images/result.png)


### Graph showing:
### Actual vs Predicted energy consumption
![Full Graph](images/result_zoomed.png)
---

## 🚀 How to Run

### Step 1: Clone Repository

```bash
git clone https://github.com/Prashanth-Kulal1/AI-Energy-Forecasting-System.git
cd AI-Energy-Forecasting-System
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run Project

```bash
python main.py
```

---

## 📂 Project Structure

```
AI-Energy-Forecasting/
│
├── data/                      # Raw dataset
│   └── AEP_hourly.csv
│
├── docs/                      # Documentation (future use)
│
├── images/                    # Graph outputs (for README)
│   ├── result.png
│
│
├── models/                    # Saved ML models (future use)
│
├── notebooks/                 # Jupyter notebooks (optional)
│
├── outputs/                   # Model outputs
│   └── predictions.csv
│
├── src/                       # Core project code
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   ├── predict.py
│   └── visualize.py
│
├── venv/                      # Virtual environment (DO NOT UPLOAD)
│
├── .gitignore                 # Ignore unnecessary files
├── main.py                    # Entry point
├── README.md                  # Project documentation
└── requirements.txt           # Dependencies

```

---

## 🧠 Key Learnings

* Time-series forecasting concepts
* Feature engineering using lag variables
* Model evaluation techniques
* Real-world dataset handling
* End-to-end ML pipeline development

---

## 🎯 Future Improvements

* 🔮 Predict next 24 hours (future forecasting)
* 🌐 Build Streamlit dashboard
* 📊 Feature importance visualization
* 📉 Error analysis graphs

---

## 👨‍💻 Author

**Prashanth Kulal**

* GitHub: https://github.com/Prashanth-Kulal1
* LinkedIn: www.linkedin.com/in/prashanth-kulal-10266328b

---

## ⭐ If you found this useful

Give this repo a ⭐ and share it!
