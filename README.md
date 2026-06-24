# 📱 Google Play Store Prediction

## Overview

Google Play Store Prediction is a Machine Learning web application built using Streamlit. The project predicts whether an Android application is **Free** or **Paid** based on key app features such as Rating, Reviews, Installs, and Price.

This project demonstrates the complete machine learning workflow including data preprocessing, model training, feature encoding, and deployment using Streamlit.

---

## Features

✅ Interactive Streamlit Web Interface

✅ Predicts App Type (Free or Paid)

✅ Real-Time User Input

✅ Machine Learning-Based Prediction

✅ Easy-to-Use Dashboard

---

## Dataset

The model is trained using Google Play Store application data containing various app attributes such as:

- Rating
- Reviews
- Installs
- Price
- App Type (Target Variable)

---

## Machine Learning Model

- Decision Tree Classifier
- Feature Encoding using Label Encoder
- Model Serialization using Joblib

---

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib

---

## Project Structure

```text
google-play-prediction/
│
├── app.py
├── decision_tree_model.pkl
├── features.pkl
├── type_encoder.pkl
├── googleplaystore.csv
├── requirements.txt
└── README.md
```

---

## How It Works

The user provides:

- App Rating
- Number of Reviews
- Number of Installs
- Price

The trained Decision Tree model processes these inputs and predicts whether the application belongs to:

- Free
- Paid

---

## Installation

### Clone Repository

```bash
git clone https://github.com/barunkumarsamal2006-svg/google-play-prediction.git
```

### Navigate to Project Folder

```bash
cd google-play-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

---

## Sample Input

| Feature | Example |
|----------|----------|
| Rating | 4.5 |
| Reviews | 50000 |
| Installs | 1000000 |
| Price | 0 |

---

## Future Improvements

- Add more app features
- Improve model accuracy
- Deploy on Streamlit Cloud
- Add visualization dashboard
- Compare multiple ML algorithms

---

## Author

**Barun Kumar Samal**

GitHub: https://github.com/barunkumarsamal2006-svg

---

## License

This project is created for educational and learning purposes.
