# 🛍️ E-commerce Product Recommendation System
An intelligent recommendation engine that helps online retailers suggest products to customers based on purchase history and behavioral patterns.
![Screenshot Of App](assets/Screenshot.png)
Built with **Python**, **Pandas**, **Scikit-Learn**, and **Streamlit**.
---
## 📌 Features
- 📊 **Popularity-Based Recommendations** – Suggests top-selling items across all users.
- 👥 **User-Based Collaborative Filtering** – Personalized suggestions based on similar users' behavior.
- 🧠 Model building in Jupyter Notebook
- ⚡ Fast, interactive web UI with Streamlit
- 📁 Clean project structure for scalability
---
📦 E-commerce-Product-Recommendation/
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   └── Screenshot.png
├── data/
│   └── data.csv
├── notebooks/
│   └── Untitled.ipynb
└── output/
    └── user_recommendations.csv 
---
## 📊 Dataset
- Source: [E-Commerce Data from UCI on Kaggle]( https://www.kaggle.com/code/chrisbow/e-commerce-eda-and-segmentation-with-r/input)
- File: `data.csv`
- Format: This dataset was provided by the UCI Machine Learning Repository and originally collected by researchers or organizations for academic use.
---
## ⚙️ How to Run
Make sure Python is installed, then run the following:
pip install -r requirements.txt
streamlit run app.py
