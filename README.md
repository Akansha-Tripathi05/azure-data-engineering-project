Azure Data Engineering Pipeline:

Overview:
This project demonstrates an end-to-end data engineering pipeline built using Azure services. The pipeline ingests data from an external HTTP source, stores it in Azure Data Lake Storage (ADLS Gen2), and processes it using Azure Databricks following the Medallion Architecture (Bronze, Silver, Gold).

Architecture:
HTTP Source → Azure Data Factory → ADLS (Bronze) → Databricks → Silver → Gold

Tech Stack:
Azure Data Factory (ADF)
Azure Data Lake Storage Gen2 (ADLS)
Azure Databricks
PySpark
GitHub

Pipeline Workflow:
Data is ingested from an HTTP source using Azure Data Factory
Raw data is stored in the Bronze layer in ADLS
Azure Databricks processes and cleans the data (Silver layer)
Aggregated and business-ready data is stored in the Gold layer
The pipeline is fully automated using ADF

Feature:
End-to-end data pipeline implementation
Medallion Architecture (Bronze, Silver, Gold)
Automated workflow orchestration using ADF
Integration between ADF and Databricks
Parameterized pipeline (ADF → Databricks)
Scalable and production-ready design

How to Run?
Create Azure Data Factory and Databricks workspace
Configure ADLS Gen2 storage
Set up ADF pipeline for data ingestion
Connect ADF with Databricks using access token
Run the pipeline to process data end-to-end

Key Learnings:
Building scalable ETL pipelines in Azure
Working with distributed data processing using PySpark
Implementing Medallion Architecture
Orchestrating workflows using ADF
Passing parameters from ADF to Databricks

Future Improvements:
Implement incremental data loading
Add partitioning for performance optimization
Add monitoring and logging
CI/CD pipeline integration

Author:
Akansha Tripathi