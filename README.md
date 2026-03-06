# AI Network Intrusion Detection System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Model-RandomForest-green)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Status](https://img.shields.io/badge/Project-Complete-brightgreen)

## Overview

This project implements a **Machine Learning-based Network Intrusion Detection System (NIDS)** using the **NSL-KDD dataset**. The system analyzes network traffic and detects potential cyber attacks using a trained **Random Forest classifier**.

An interactive **Streamlit dashboard** allows users to upload network traffic logs and view predictions, attack statistics, and threat metrics in real time.

---

## Features

- Machine Learning based **intrusion detection**
- **Multi-class attack classification** (not just attack vs normal)
- Interactive **Streamlit dashboard**
- Upload network traffic CSV files for analysis
- **Threat score generation**
- **Attack distribution visualization**
- **Model feature importance visualization**

---

## Dataset

This project uses the **NSL-KDD dataset**, an improved version of the KDD Cup 1999 dataset commonly used for network intrusion detection research.

The dataset includes network traffic features such as:

- Protocol type
- Service
- Flag status
- Source bytes
- Destination bytes
- Error rates
- Connection statistics

These features allow the model to learn patterns associated with malicious network behavior.

---

## Model

The system uses a **Random Forest Classifier** for intrusion detection.

Random Forest was selected because it:

- Performs well on tabular security datasets
- Handles nonlinear feature relationships
- Is resistant to overfitting
- Provides interpretable **feature importance scores**

---

## Feature Importance

The model identifies which network traffic features are most useful for detecting attacks.

Example feature importance visualization:

![Feature Importance](feature_importance.png)

This helps understand which traffic patterns contribute most to attack detection.

---

## Model Performance

Accuracy: ~97%

Precision: High weighted precision across attack classes  
Recall: High recall indicating strong detection of malicious traffic

Evaluation metrics are printed during model training.

---

## Technologies Used

- Python
- Scikit-learn
- Pandas
- Streamlit
- Joblib
- Matplotlib
- Scapy (optional for live packet detection)

---

## Project Structure

```
ai-network-intrusion-detection-system
│
├── KDDTrain+.txt
├── train_model.py
├── app.py
├── model.pkl
├── label_encoder.pkl
├── cat_encoders.pkl
├── feature_importance.png
├── requirements.txt
├── README.md
└── test_sample.csv
```

---

## Installation

Clone the repository:

```
git clone https://github.com/yourusername/ai-network-intrusion-detection-system.git
cd ai-network-intrusion-detection-system
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Train the Model

Run the training script:

```
python train_model.py
```

This will generate:

```
model.pkl
label_encoder.pkl
cat_encoders.pkl
```

---

## Run the Dashboard

Start the Streamlit application:

```
streamlit run app.py
```

The dashboard will open at:

```
http://localhost:8501
```

---

## Usage

### CSV Detection Mode

Upload a CSV file containing network traffic features.

The system will:

1. Process the traffic data
2. Detect potential intrusions
3. Assign threat scores
4. Display attack statistics

### Live Packet Detection (Optional)

The system can also capture live packets using **Scapy** and run intrusion detection in real time.

---

## Example Dashboard Metrics

Example dashboard output:

```
Total Connections: 120
Detected Attacks: 18
```

Predicted attack types may include:

```
normal
neptune
smurf
portsweep
```

---

## Future Improvements

Possible extensions include:

- Deep learning based intrusion detection models
- Real-time network traffic visualization
- Integration with SIEM or alerting systems
- Automated threat alerts
- Advanced anomaly detection techniques

---

## Author

Developed as a project demonstrating the application of **Machine Learning and Cybersecurity** techniques for network intrusion detection.
