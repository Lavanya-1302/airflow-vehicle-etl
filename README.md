# 🚀 Airflow Vehicle ETL Pipeline

## 📌 Project Overview
This project implements an **automated ETL pipeline** using Apache Airflow.  
It transforms raw vehicle data into a cleaned dataset and integrates **automation, monitoring, and real-time alerting**.

---

## 🛠️ Tech Stack
- Python
- Apache Airflow
- Docker
- Pandas

---

## 📂 Project Structure
airflow-vehicle-etl/
├── dags/
├── scripts/
├── data/
├── images/
├── README.md

---
## 📌 Milestone 1: ETL Pipeline Design & Implementation

### 📖 Introduction
This project focuses on building an **automated ETL (Extract, Transform, Load) pipeline** for vehicle data.  
Raw data is often inconsistent and difficult to analyze, so this pipeline cleans, transforms, and prepares it for analytics.

The system uses:
- Python for ETL logic  
- Apache Airflow for orchestration  
- Docker for deployment  

---

### ❗ Problem Statement
Raw datasets often contain:
- Duplicate records  
- Missing values  
- Inconsistent formats  

Manual processing is time-consuming and error-prone.  
This project solves this by creating an **automated ETL pipeline**.

---

### 🎯 Objectives
- Design ETL pipeline  
- Clean and preprocess data  
- Perform feature engineering  
- Automate workflow using Airflow  
- Deploy using Docker  

---

### 🛠️ Technologies Used
- Python  
- Pandas, NumPy  
- Apache Airflow  
- Docker  

---

### 📊 Dataset
- Source: `data/raw/trips.csv`  
- Contains:
  - Vehicle name  
  - Year  
  - Selling price  
  - KM driven  
  - Fuel type  
  - Transmission  
  - Owner details  

---

### 🏗️ ETL Workflow
![Milestone 1 Workflow](images/dagGrapg.png)

```mermaid
graph LR
A[Raw Data] --> B[Extract]
B --> C[Transform]
C --> D[Load]
D --> E[Processed Data]
⚙️ ETL Phases
🔹 Extract
Reads raw CSV data
Loads into dataframe
Stores intermediate file
🔹 Transform
Removes duplicates
Handles missing values
Feature Engineering:
price_per_km = selling_price / km_driven
car_age = 2026 - year
🔹 Load
Stores cleaned dataset in:
data/final/loaded_data.csv
🔄 Airflow Orchestration
DAG Name: new_vehicle_test
Tasks:
extract
transform
load

👉 Workflow:

extract → transform → load
📈 Results
All tasks executed successfully
Pipeline runtime ~6 seconds
Clean dataset generated
🐳 Docker Deployment
Used Docker for environment setup
Services:
Airflow scheduler
Webserver
Database

Run using:

docker-compose up
⚠️ Challenges
Airflow import errors
Path issues
Docker configuration problems
🔧 Solutions
Fixed module paths
Corrected directory structure
Debugged Docker setup
🚀 Future Improvements
Cloud integration (AWS S3)
Real-time data processing
Data warehouse integration
ML-based predictions

# 📌 Milestone 2: Development

# 🎯 Objectives
- Build ETL pipeline modules
- Design Airflow DAG
- Enable modular structure

## ✅ Implementation
- Created **extract, transform, load scripts**
- Designed DAG workflow
- Configured Airflow environment
- Implemented data passing using XCom

![Milestone2 DAG](images/table.png)

## ⚠️ Challenges
- DAG import errors  
- Docker issues  
- File path problems  

## 🔧 Solutions
- Fixed module paths  
- Corrected Docker setup  
- Verified DAG folder structure  

---

# 📌 Milestone 3: Automation & Monitoring

## 🎯 Objectives
- Automate ETL pipeline  
- Implement task orchestration  
- Enable logging and monitoring  
- Add real-time alerts  

---

## ⚙️ DAG Configuration
- **DAG ID:** milestone_3_two_tasks  
- **Schedule:** Manual Trigger  
- **Retries:** 1  
- **Retry Delay:** 2 minutes  

---

## 🔄 Workflow
1. Data is extracted  
2. Data is cleaned (null removal + car_age column)  
3. Processed data is stored  
4. Discord alert is sent  
5. Logs are generated  

---

## 🧩 Tasks

### 1. automated_cleaning_task
- Reads data from: `/opt/airflow/data/raw/`
- Removes null values  
- Creates `car_age = 2026 - year`  
- Stores cleaned data  

### 2. send_discord_alert_task
- Sends alert using Discord webhook  
- Includes:
  - DAG ID  
  - Task ID  
  - Execution time  
  - Status  

---

## 🔗 Task Dependency
automated_cleaning_task → send_discord_alert_task

---

## 📊 Features Implemented
- Automation using Airflow  
- Task orchestration  
- Logging system  
- Real-time Discord alerts  
- Retry mechanism  

---

## 📈 Monitoring
Using Airflow UI:
- Track DAG execution  
- Monitor task status  
- View logs  

---

## 🧪 Results
- Successful pipeline execution  
- Cleaned dataset generated  
- Alerts triggered successfully  

---

## ⚠️ Challenges & Fixes

### Challenges
- Discord webhook errors  
- Message formatting issues  
- Airflow integration issues  

### Solutions
- Fixed webhook configuration  
- Improved message format  
- Verified task execution flow  

---

## 🎯 Final Outcome
- Fully automated ETL pipeline  
- Real-time monitoring enabled  
- Reliable alert system implemented  

---

## 🚧 Limitations
- Requires internet for alerts  
- Monitoring limited to Airflow UI  

---

## 🚀 Future Improvements
- Cloud integration (AWS/GCP)  
- Real-time streaming  
- Multi-platform alerts (Slack, Teams)  

---

## 📸 Screenshots

### DAG Execution

### Logs Output
![Logs](images/log3_1.png)
![Logs](images/log3_2.png)
![Logs](images/alerts.png)

---

## 👩‍💻 Author
Lavanya K  
- GitHub: https://github.com/Lavanya-1302  
- LinkedIn: https://www.linkedin.com/in/kummagiri-lavanya-2277550304