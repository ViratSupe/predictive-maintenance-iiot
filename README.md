# 🏭 AI-Powered Predictive Maintenance for IIoT
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-%23FE4B4B.svg?style=for-the-badge&logo=streamlit&logoColor=white)

> **Transforming raw industrial sensor data into actionable, real-time health alerts to prevent catastrophic engine failure.**

### 🔴 Live Dashboard Demo
![Predictive Maintenance App Demo](demo.gif)

---

## 📌 The Product Vision
In Industrial IoT (IIoT), unexpected machinery downtime costs millions. This project bridges the gap between hardware sensors and software intelligence. By predicting the **Remaining Useful Life (RUL)** of turbofan engines, this machine learning pipeline enables plant managers to shift from reactive repairs to proactive, condition-based maintenance.

## 🧠 System Architecture

| Phase | Technology & Technique | Objective |
| :--- | :--- | :--- |
| **Data Ingestion** | `Pandas`, `NumPy` | Processed 21 multivariate time-series sensors from the NASA CMAPSS dataset. |
| **Feature Engineering** | `StandardScaler`, Correlation Math | Isolated critical degradation signals (e.g., Static Pressure, Fan Speed) and removed zero-variance dead sensors. |
| **Predictive Modeling** | `RandomForestRegressor` | Trained an ensemble model to capture non-linear degradation, achieving an **$R^2$ of 0.72** and an **RMSE of ~36 cycles**. |
| **User Interface** | `Streamlit` | Built an interactive web dashboard for real-time manual sensor input and health scoring. |

---

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/predictive-maintenance-iiot.git](https://github.com/yourusername/predictive-maintenance-iiot.git)
cd predictive-maintenance-iiot

2. Set Up the Environment
Bash
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate

pip install -r requirements.txt

3. Launch the Application
Bash
streamlit run app.py
Note: The raw NASA train_FD001.txt dataset is required to run the Jupyter Notebook EDA and is available via the public CMAPSS repository.