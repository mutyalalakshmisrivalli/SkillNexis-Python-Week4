# SkillNexis Python Programming Internship – Week 4

## Project Overview

This folder contains the complete Week 4 submission work in one place:

- **1 Capstone Project:** Employee Data Analysis
- **5 Practice Projects:** Contact Book, Simple Calculator, Email Automation, Weather App, and Cryptocurrency Price Tracker

Each project is kept in its own folder with its own `main.py` file. All projects are documented together in this README.

## Folder Structure

```text
SkillNexis_Week4_All_Projects/
|
|-- README.md
|
|-- 01_Capstone_Employee_Data_Analysis/
|   |-- main.py
|   |-- employee_data.csv
|   |-- high_salary_employees.csv  (created after running)
|
|-- 02_Practice_Contact_Book/
|   |-- main.py
|
|-- 03_Practice_Simple_Calculator/
|   |-- main.py
|
|-- 04_Practice_Email_Automation/
|   |-- main.py
|
|-- 05_Practice_Weather_App/
|   |-- main.py
|
|-- 06_Practice_Cryptocurrency_Price_Tracker/
    |-- main.py
```

## 1. Capstone Project – Employee Data Analysis

**Technologies:** Python, Pandas, CSV

This project reads employee information from a CSV file and performs basic data analysis.

**Features**
- Loads and displays employee records using Pandas.
- Calculates the average salary.
- Counts employees in each department.
- Filters employees based on a salary threshold entered by the user.
- Exports the filtered records to `high_salary_employees.csv`.

**Run the project**

Open the `01_Capstone_Employee_Data_Analysis` folder in VS Code Terminal and run:

```bash
python -m pip install pandas
python main.py
```

Enter a salary threshold when prompted, for example `50000`.

**Dataset note:** The included CSV is sample data for testing. If the internship specifically requires the Kaggle Employee Dataset, replace the sample file with the required dataset and ensure that it contains the columns `EmployeeID`, `Name`, `Department`, and `Salary`.

## 2. Practice Project – Contact Book

**Concepts:** Dictionary, functions, loops, conditional statements

A menu-driven program to add, view, search, update and delete contact names and phone numbers.

**Run**

```bash
cd 02_Practice_Contact_Book
python main.py
```

## 3. Practice Project – Simple Calculator

**Concepts:** Functions, parameters, return values, conditional statements

A calculator that performs addition, subtraction, multiplication and division. It also handles division by zero.

**Run**

```bash
cd 03_Practice_Simple_Calculator
python main.py
```

## 4. Practice Project – Email Automation

**Concepts:** `smtplib`, `email.message`, automation

Sends a personalized email with a subject and message using Gmail SMTP.

**Setup**
1. Configure `SENDER_EMAIL` and `APP_PASSWORD` in `main.py`.
2. Use a Gmail App Password (where available); Google requires 2-Step Verification for App Passwords.
3. Do not use your normal Gmail password.

**Run**

```bash
cd 04_Practice_Email_Automation
python main.py
```

Keep email credentials private. Do not commit real passwords to GitHub.

## 5. Practice Project – Weather App

**Concepts:** API integration, JSON, HTTP requests

Retrieves current weather information for a city using the OpenWeather API.

**Setup**
1. Create an API key at [OpenWeather](https://openweathermap.org/api).
2. Add the key to `API_KEY` in `main.py`.

**Run**

```bash
cd 05_Practice_Weather_App
python main.py
```

Keep the API key private. A new key may take some time to become active.

## 6. Practice Project – Cryptocurrency Price Tracker

**Concepts:** API integration, JSON, HTTP requests

Retrieves the latest available USD prices and 24-hour changes for Bitcoin, Ethereum and Dogecoin using CoinGecko's public API.

**Run**

```bash
cd 06_Practice_Cryptocurrency_Price_Tracker
python main.py
```

An internet connection is required. Public API rate limits may apply.

## Requirements

- Python 3.10 or later
- Pandas for the Employee Data Analysis capstone
- Internet connection for Email, Weather and Cryptocurrency modules
- Gmail App Password for Email Automation
- OpenWeather API key for the Weather App

The Contact Book and Calculator use Python's built-in libraries and do not need extra package installation.

## Final Verification Checklist


**Internship:** SkillNexis – Python Programming  
**Module:** Week 4 – Capstone Project and Practice Set
