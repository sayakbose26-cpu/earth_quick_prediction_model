# 🌍 Earthquake Prediction & Alert System

A Machine Learning project that predicts the **earthquake alert level** based on earthquake-related measurements.

The model classifies an earthquake into four alert levels:

🟢 **Green** → LOW  
🟡 **Yellow** → MODERATE  
🟠 **Orange** → HIGH  
🔴 **Red** → SEVERE  

## 📊 Input Features

The model uses only 5 features:

| Feature | Description |
|---|---|
| `depth` | Depth of the earthquake |
| `sig` | Significance value |
| `mmi` | Modified Mercalli Intensity |
| `cdi` | Community Decimal Intensity |
| `magnitude` | Earthquake magnitude |

## 🤖 Machine Learning

The project uses a classification model trained on historical earthquake data.

The model predicts one of four classes:

```text
Green
Yellow
Orange
Red
```

## 📈 Classification Report

```text
              precision    recall  f1-score

Green            1.00       0.88      0.93
Orange           0.89       0.97      0.93
Red              0.97       0.92      0.94
Yellow           0.86       0.92      0.89

Accuracy: 0.92
```

### Overall Performance

The model achieved an overall **92% accuracy** on the test data.

## 🔮 Sample Prediction

Run:

```bash
python predict.py
```

Enter the required earthquake information:

```text
Enter Depth: 10
Enter Sig: 500
Enter MMI: 3
Enter CDI: 3
Enter Magnitude: 4.2
```

Example output:

```text
========================================
       EARTHQUAKE ALERT SYSTEM
========================================

Predicted Alert: GREEN
Severity: LOW

Risk Level:
- Low earthquake activity
- Limited potential impact
- Normal monitoring recommended

========================================
```

### 🟡 Yellow Alert

```text
========================================
       EARTHQUAKE ALERT SYSTEM
========================================

Predicted Alert: YELLOW
Severity: MODERATE

Risk Level:
- Moderate earthquake activity
- Noticeable shaking may occur
- Monitoring is recommended

========================================
```

### 🟠 Orange Alert

```text
========================================
       EARTHQUAKE ALERT SYSTEM
========================================

Predicted Alert: ORANGE
Severity: HIGH

Risk Level:
- Strong earthquake activity
- Significant shaking may occur
- Possible infrastructure impact

========================================
```

### 🔴 Red Alert

```text
========================================
       EARTHQUAKE ALERT SYSTEM
========================================

Predicted Alert: RED
Severity: SEVERE

Risk Level:
- Severe earthquake activity
- Strong shaking may occur
- Possible building and infrastructure damage
- Potential injuries

========================================
```

## 🚀 How to Run

Install the required libraries:

```bash
pip install pandas numpy scikit-learn joblib
```

Train the model:

```bash
python train.py
```

Run the prediction program:

```bash
python predict.py
```

## 📁 Project Files

```text
dataset/
train.py
predict.py
dataset.py
earthquake_model.pkl
README.md
```

## 🎯 Project Features

- Earthquake alert classification
- Four alert levels
- Green, Yellow, Orange and Red severity system
- Uses depth, sig, mmi, cdi and magnitude
- Machine learning classification
- Classification report
- Command-line prediction
- Saved trained model

## ⚠️ Disclaimer

This project is created for educational and machine learning purposes. It should not be used as an official earthquake warning or emergency-response system.
