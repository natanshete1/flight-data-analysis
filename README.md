# Flight Data Analysis CLI Project

## Overview
This Data Engineering project provides a CLI (Command Line Interface) tool to analyze flight delays and cancellations. It ingests raw CSV data into a SQL database and performs data cleaning, manipulation, and visualization.

The goal is to help users identify which airlines have the highest average delays and visualize performance metrics.

## Dataset
**Source:** Kaggle - 2015 Flight Delays and Cancellations.
**Content:** The dataset contains information about flight schedules, including airline carriers, departure delays, and flight dates.

## Features
* **ETL Pipeline:** Ingests raw CSV data into a SQLite database using SQLAlchemy.
* **Data Cleaning:** Removes duplicates and handles missing values (e.g., filling null delays with 0).
* **Dynamic Analysis:** Allows users to filter analysis by specific Airline codes.
* **Visualization:** Generates interactive bar charts using Plotly.

## Requirements
* Python 3.x
* pandas
* plotly
* sqlalchemy

## How to Run

### 1. Setup & Ingestion
First, load the raw data into the database:
```bash
python etl_pipeline.py