# AI Financial Analysis Dashboard 📈

![Streamlit Status](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python Version](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)

An AI-powered, interactive financial dashboard built with Streamlit and Python. This application generates automated financial metrics, visualizes revenue vs. profit trends using Plotly, and provides dynamic AI-like commentary based on the underlying data growth.

## ✨ Features
*   **Automated KPI Tracking**: Instantly calculates and displays Total Revenue and Average Profit Margin.
*   **Interactive Visualizations**: Utilizes `plotly.express` to render dynamic, interactive line charts tracking multi-year financial performance.
*   **Dynamic Insight Generation**: Features a programmatic rule-based engine that calculates year-over-year growth and generates automated financial commentary (e.g., "Strong revenue growth observed with improving profitability.").

## 🛠️ Tech Stack
*   **Frontend/App Framework:** [Streamlit](https://streamlit.io/)
*   **Data Manipulation:** `pandas`, `numpy`
*   **Data Visualization:** `plotly`

## 🚀 How to Run Locally

If you want to run this application on your local machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/henzobenn/ai-financial-analyst.git
   cd ai-financial-analyst/ai-financial-dashboard
   ```

2. **Install the dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the app:**
   ```bash
   streamlit run financial_dashboard.py
   ```
   *Alternatively, on Windows, you can simply double-click the `run.bat` file.*

## 📂 Project Structure
```text
ai-financial-dashboard/
├── financial_dashboard.py   # Main Streamlit application logic
├── requirements.txt         # Python package dependencies
└── run.bat                  # Windows batch execution script
```

## 🤝 Contact
Created by **Uttaran Biswas** 
*   **GitHub:** [@henzobenn](https://github.com/henzobenn)
*   **Portfolio:** [View My Portfolio](https://github.com/henzobenn) <!-- Replace with your live portfolio link once hosted! -->
