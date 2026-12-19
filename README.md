# Task 1 - Data Cleaning and Preprocessing

This is my Task 1 submission for the Elevate Labs Data Analyst Internship. I worked on cleaning the Netflix Movies and TV Shows dataset to get it ready for analysis.

## File
- `netflix cleaned task 1.xlsx` (8,807 rows, 12 columns)

## What I did
- Checked for missing values across all columns (`director`, `cast`, `country`, `date_added`, and `rating`) and filled the blank cells with `"Not Given"` so there are no nulls left.
- Checked for duplicate rows and made sure there are none in the final file.
- Kept all column headers clean, lowercase, and without spaces (using underscores instead).
- Verified the data types, like making sure `release_year` is a proper number and `type` only has `Movie` and `TV Show`.

## Tools
Excel / Python (Pandas)


# Task 2: Data Visualization and Storytelling
<img width="2928" height="1668" alt="Code_Generated_Image" src="https://github.com/user-attachments/assets/432320a2-4cc3-4073-b82d-d40033d244d9" />


## About the Task

This task is part of my Data Analyst Internship at Elevate Labs.

The main aim of this task is to understand sales data using different charts and visualizations. I worked with the Superstore sales dataset to identify sales trends, compare different product categories, and understand which regions performed better.

## Tools Used

- Power BI
- Superstore Sales Dataset

## What I Did

I analyzed the Superstore sales data and used visualizations to understand the overall sales performance.

I focused on:
- Analyzing total sales and yearly sales growth.
- Comparing sales across different regions.
- Finding the top-performing product categories.
- Understanding monthly sales trends.
- Identifying useful insights from the charts.

I also prepared a visual report explaining the important findings.

## Key Findings

- Total sales were approximately $2.26 million.
- Sales increased by around 50% from 2015 to 2018.
- The West region had the highest sales.
- Phones and Chairs were among the top-selling sub-categories.
- September, November, and December showed strong sales performance.

## Files Included

- **Sales_Storytelling_Report.pdf** – Contains the visualizations, findings, and business recommendations.


## Conclusion

Through this task, I learned how data visualization helps in understanding business performance. I also understood how to select suitable charts, identify trends, and explain important findings in a simple way.

This task helped me improve my data analysis and storytelling skills.

# Task 3 - SQL for Data Analysis

## About
This is my third task for the Data Analyst Internship at Elevate Labs. I used SQLite Online to work with a sample E-commerce database and perform SQL analysis.

## Tools Used
- SQLite Online
- SQL
- GitHub

## What I Did
- Created tables and inserted sample data.
- Used SELECT, WHERE, ORDER BY, and GROUP BY.
- Practiced INNER, LEFT, and RIGHT JOIN.
- Used SUM, AVG, and subqueries.
- Created views and indexes.
- Captured screenshots of query results.

## What I Learned
I learned how to retrieve, filter, combine, and analyze data using SQL. I also understood how to handle basic SQL errors.

## Conclusion
This task helped me improve my SQL knowledge and gain practical experience in data analysis.

**Internship:** Elevate Labs - Data Analyst  
**Task:** 3 - SQL for Data Analysis



Task 4 – Superstore Dashboard Design
Project Overview

This project analyses annual Superstore sales and profit data from 2014 to 2017 to answer one key business question:

Did higher sales also lead to improved profitability?

Four dashboard mockups were designed to present the overall business performance, sales trends, profit trends, and a detailed analysis of 2017.

Key Findings
Sales increased by 20.4% in 2017.
Profit increased by 14.2% in 2017.
Profit margin decreased from 13.4% to 12.7%.

These findings show that although sales and profit increased, profitability did not grow at the same pace as sales.

Dashboard Components

The project includes four dashboard views:

Overall Performance – Overview of key sales and profit KPIs.
Sales Trends – Annual sales performance from 2014 to 2017.
Profit Trends – Annual profit and profit margin analysis.
2017 Performance Analysis – Closer examination of sales growth, profit growth, and margin changes.
Key Features
KPI calculations for sales, profit, and profit margin.
Annual performance comparisons.
Proposed year-filter functionality.
Answers to seven dashboard-related interview questions.
Four dashboard mockups designed to support business decision-making.
Key Insight

The 2017 results demonstrate why dashboards should display both profit and profit margin alongside sales. Higher revenue does not necessarily mean improved profitability.

Order-level data would be required to investigate the reasons behind the decline in profit margin.

Project Report

The complete seven-page report includes all four dashboard mockups, KPI calculations, proposed filter behaviour, and answers to the seven interview questions.

📄 View Task 4 Dashboard Report (PDF)

Data Source

Superstore Annual Sales Summary

Task: Task 4 – Superstore Dashboard Design
Period: 2014–2017
Focus: Sales Performance, Profitability Analysis, and Dashboard Design


Task 5 – Titanic Exploratory Data Analysis (EDA)
Project Overview

This project explores the Titanic passenger dataset using Python to understand how different factors influenced passenger survival.

The analysis uses Pandas, Matplotlib, and Seaborn to investigate survival patterns based on sex, passenger class, age, and fare.

Key Findings
Total passengers analysed: 891
Passengers survived: 342
Overall survival rate: 38.38%
First-class survival rate: 62.96%
Third-class survival rate: 24.24%

The analysis highlights differences in survival rates across passenger groups, particularly by ticket class.

Tools & Technologies
Python
Pandas
Matplotlib
Seaborn
Jupyter Notebook
Google Colab
Analysis Performed
Data loading and inspection.
Data cleaning and preprocessing.
Handling missing values.
Exploratory data analysis.
Survival analysis by sex.
Survival comparison by passenger class.
Age and fare distribution analysis.
Data visualization using charts and plots.
Project Files
PDF Report: Contains visualizations, key findings, and answers to interview questions.
Jupyter Notebook: Contains data cleaning steps, validation checks, analysis, and visualizations.
How to Run the Analysis
Open the Jupyter Notebook or upload it to Google Colab.
Place train.csv.xlsx or train.csv in the working directory.
Run the notebook cells in order.
If neither local file is available, the notebook loads the public Titanic CSV dataset.
Important Note

The PDF report uses the original notebook outputs. The revised code preserves numeric ticket IDs, but it has not been rerun against the original workbook.

Conclusion

The exploratory analysis shows that survival was not evenly distributed among Titanic passengers. Passenger class was an important factor, with first-class passengers having a substantially higher survival rate than third-class passengers.

This project demonstrates practical skills in Python-based data cleaning, exploratory data analysis, statistical summaries, and data visualization.

Task: Task 5 – Titanic Exploratory Data Analysis
Dataset: Titanic Passenger Dataset
Focus: Data Cleaning, Survival Analysis, EDA, and Visualization
