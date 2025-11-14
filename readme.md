 End-to-End E-Commerce Analytics Pipeline

![Dashboard Preview](dashboard/dashboard_preview.png)

 📖 Overview
This project is a "pro-level" end-to-end data analytics pipeline built to showcase skills in ETL, data warehousing, SQL modeling, and business intelligence.

We simulate a real-world scenario by taking raw, messy e-commerce data from multiple CSV files, building an automated pipeline to clean and load it into a SQL Server database, modeling it for analysis, and finally building a 4-page executive dashboard in Power BI.

 🛠️ Tech Stack
 Python: Used for the main ETL pipeline (with Pandas for transformation).
 SQL Server: Acts as the data warehouse (DWH) for storing and modeling the data.
 SQL: Used to create analytical views, perform aggregations, and build an RFM segmentation model.
 Power BI: Used for the final visualization and dashboard.

 ✨ Key Features
 Automated ETL: A single Python script (`etl/load_data.py`) extracts data from 9 different CSVs, cleans and transforms it, and loads it into a SQL Server database.
 Data Modeling (SQL): Instead of connecting Power BI to raw tables, we use SQL `VIEWS` to create a clean, high-performance analytical layer.
 Advanced Analytics (RFM): Includes a robust Recency, Frequency, Monetary (RFM) model (`v_customer_rfm`) to segment customers for marketing.
 Interactive Dashboard: A 4-page Power BI report covering:
    1.  Executive Summary: High-level KPIs (Revenue, AOV, etc.).
    2.  Customer & RFM: A deep-dive into customer segments and behavior.
    3.  Logistics: Analysis of delivery performance, late orders, and seller performance.
    4.  Product Deep-Dive: Revenue and pricing by product category.

 🚀 How to Run This Project

 1. Prerequisites
 Python 3.x
 Microsoft SQL Server (with SSMS)
 Power BI Desktop

 2. Get the Data
This project uses the "Brazilian E-Commerce Public Dataset by Olist" from Kaggle.
 Action: [Download the data here](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
 Unzip the files and place all the `.csv` files into a new folder named `data/` in the root of this project. (This `data/` folder is ignored by Git and will not be uploaded).

 3. Setup
1.  Clone the Repository:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/ecommerce-analytics-pipeline.git](https://github.com/YOUR_USERNAME/ecommerce-analytics-pipeline.git)
    cd ecommerce-analytics-pipeline
    ```
2.  Create Python Environment & Install Libraries:
    ```bash
    python -m venv .venv
    .\.venv\Scripts\activate  (Windows)
     or
     source .venv/bin/activate (Mac/Linux)

    pip install -r requirements.txt
    ```
3.  Set up SQL Server:
     Open SSMS and create a new, empty database named `olist_db`.
     Update the `server_name` in `etl/load_data.py` to match your local SQL Server instance (e.g., `localhost\\SQLEXPRESS`).

 4. Run the Pipeline
1.  Run the ETL script:
    ```bash
    python etl/load_data.py
    ```
     (Wait for it to finish loading all tables.)
2.  Run the SQL script:
     Open `sql/create_views.sql` in SSMS.
     Ensure you are connected to the `olist_db` database.
     Execute the entire script to create the three views.
3.  View the Dashboard:
     Open `dashboard/ecommerce_dashboard.pbix`.
     Click the "Refresh" button in the Home ribbon to pull in the data from your local SQL Server.