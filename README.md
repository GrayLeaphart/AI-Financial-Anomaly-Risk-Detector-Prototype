# AI Financial Risk Dashboard

This is a Flask-based dashboard application that tracks and visualizes financial transactions while detecting anomalies and potential risks using an AI model - Isolation Forest.

This prototype automatically detects anomalies in your dataset, so the dashboard is immediately functional without manual labeling.This is for showcasing my AI/ML skills to potential employers.


## Features

- **Interactive Dashboard:** Visualize transactions with risk scores and anomaly flags.
- **Visualizations:** Uses Chart.js for dynamic, interactive graphs.
- **AI-Powered Anomaly Detection:** Uses Isolation Forest to flag unusual transactions automatically.
- **Automated Data Demo:** Includes sample transactions to showcase anomalies immediately.
- **Clickable Portfolio Cards:** Highlight creator and GitHub/LinkedIn links with animated cards.
- **Future-Proof Demo:** Anomalies detected dynamically as new transactions are added.

## Project Structure

ai-financial-risk/
├── app.py # Flask main application
├── model/
│ ├── train_model.py # ML model training
│ └── anomaly_model.pkl # Trained model (after training)
├── services/
│ └── feature_engineering.py # Data preprocessing
├── static/
│ ├── css/
│ │ └── styles.css
│ ├── js/
│ │ └── charts.js
│ └── img/
│ ├── Face.png
│ ├── LeftCard.png
│ └── RightCard.png
├── templates/
│ └── dashboard.html
├── data/
│ └── transactions.csv # Sample transactions
├── database/
│ └── financial.db # Optional SQLite DB
├── README.md
└── requirements.txt


## Tech Stack

- **Backend:** Python 3.10+, Flask
- **Database:** SQLite 
- **Frontend:** HTML, CSS, JavaScript
- **Visualization:** Chart.js (via CDN)
- **AI/ML:** scikit-learn - Isolation Forest
- **Version Control:** Git / GitHub

## How to Run

Follow these steps to run the app locally:

1. **Clone the repository:**
bash - 

git clone https://github.com/YourUsername/ai-financial-risk.git
cd ai-financial-risk 

2. **Create a Python virtual environment**

python -m venv venv

3. **Activate the virtual environment**

source venv/bin/activate

4. **Install dependencies:**

pip install -r requirements.txt

5. **Train the model:**

python -m model.train_model

6. **Run the application:**

python app.py
The dashboard will be accessible at: http://127.0.0.1:5000
Sample transactions are pre-loaded to immediately show anomalies.

7. **Explore the dashboard:**

Hover over transactions to see details
Red points indicate anomalous or high-risk transactions
Click the portfolio cards to visit GitHub or LinkedIn

8. **Stopping the app:**
Press Ctrl + C in the terminal.


# Notes
- No manual anomaly labeling is required; the model flags unusual transactions automatically.

- Ensure Python 3.10+ is installed.

- Chart.js and scikit-learn handle visualization and anomaly detection; no extra setup is needed.