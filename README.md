
# News Media Fraud Detection

## Project Overview

News Media Fraud Detection is a machine learning-based application designed to classify news articles as REAL or FAKE. The project combines machine learning techniques, big-data technologies, and a Flask-based web interface to support news classification and prediction analysis.

## Key Features

- REAL/FAKE news classification
- Confidence score for predictions
- Interactive Flask web interface
- Prediction History page
- SQLite-based prediction history storage
- Metrics dashboard
- Hadoop HDFS integration
- Hadoop YARN startup support
- MySQL and Apache Sqoop components

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL, SQLite |
| Big Data | Apache Hadoop, HDFS, YARN |
| Data Transfer | Apache Sqoop |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib |

## Project Architecture

```text
News Dataset
     |
     v
MySQL Database
     |
     v
Apache Sqoop
     |
     v
Hadoop HDFS
     |
     v
Big Data Processing
     |
     v
Machine Learning Classification
     |
     v
Flask Web Application
     |
     +---- News Prediction
     |
     +---- Prediction History
     |
     +---- Metrics Dashboard
```

## Working of the Project

1. News data is used for the news classification workflow.
2. MySQL and Apache Sqoop components support data storage and transfer.
3. Hadoop HDFS is used for distributed storage of project data.
4. The machine learning model processes the submitted news text and generates a prediction.
5. The Flask application displays the predicted label as REAL or FAKE.
6. The prediction confidence is displayed to the user.
7. Prediction records are stored in SQLite.
8. Users can access previous predictions through the Prediction History page.
9. The Metrics page presents prediction-related metrics.

## Project Structure

```text
News_Media_Fraud_Detection_Project/
│
├── app.py
├── requirements.txt
├── README.md
├── start_project.sh
│
├── models/
├── templates/
├── data/
├── reports/
├── scripts/
├── sql/
├── hadoop/
│
└── .gitignore
```

## Prerequisites

- Ubuntu/Linux or Windows Subsystem for Linux (WSL)
- Python 3
- Java
- Apache Hadoop
- Apache Sqoop (for the data transfer workflow)
- MySQL (for the database workflow)
- Git

## Installation and Execution

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd News_Media_Fraud_Detection_Project
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
```

### 3. Install Python Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure Hadoop

Ensure Hadoop is installed and configured in Ubuntu.

The startup script uses the following default Hadoop location:

```bash
$HOME/hadoop-3.3.6
```

If Hadoop is installed elsewhere, set the `HADOOP_HOME` environment variable accordingly.

### 5. Start the Application

Make the startup script executable:

```bash
chmod +x start_project.sh
```

Execute the startup script:

```bash
./start_project.sh
```

The script checks the Python environment, starts HDFS and YARN if they are not already running, checks the `/news_fraud` HDFS directory, and launches the Flask application.

### 6. Access the Web Interface

Open your browser:

http://127.0.0.1:5000

Metrics dashboard:

http://127.0.0.1:5000/metrics

## Application Pages

### Home Page
Allows users to enter news content and view the REAL/FAKE prediction and confidence score.

### Prediction History
Displays previously stored prediction records.

### Metrics Dashboard
Displays prediction-related metrics through the application's dashboard.

## Requirements

Python dependencies are listed in `requirements.txt`.

Hadoop, HDFS, YARN, MySQL, and Sqoop require their respective system-level installation and configuration.

## Note

The trained model and required project data must be available in their expected locations for the application and data-processing workflows to function correctly.
