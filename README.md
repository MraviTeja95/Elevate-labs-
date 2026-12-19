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









Task 5 – Exploratory Data Analysis (EDA)

In this task, I worked on the Titanic dataset containing 891 passenger records and 12 columns. I explored the dataset using Pandas, handled missing values, checked for duplicates and performed statistical analysis.

I used histograms, boxplots, scatterplots, heatmaps and pairplots to understand the data distribution and relationships between different variables.

Key Findings

- Out of 891 passengers, 342 survived.
- The overall survival rate was 38.38%.
- Female passengers had a higher survival rate than male passengers.
- First-class passengers had better survival rates than third-class passengers.

What I Learned

Through this task, I learned how to handle missing data, identify outliers, understand correlations and interpret different visualizations. I also learned how to extract meaningful insights from raw data and present my findings in a structured report.

Tools Used

Python, Pandas, Matplotlib, Seaborn and Jupyter Notebook.





 Task 4 – Superstore dashboard design


I used annual Superstore sales and profit figures from 2014 to 2017 to answer one question: did higher sales also improve profitability? I designed four dashboard mockups covering the overall results, sales trends, profit trends and a closer look at 2017.

In 2017, sales rose 20.4% and profit rose 14.2%. Profit margin fell from 13.4% to 12.7%. This helped me understand why it is worth showing both profit and margin on a dashboard. The annual totals show when the margin fell. I would need order-level data to investigate the cause.

The [seven-page report](./Ravi_Task4_Dashboard_Report.pdf) includes the four views, KPI calculations, proposed year-filter behavior and answers to the seven interview questions.

[Data source – Superstore annual sales summary](https://rstudio-pubs-static.s3.amazonaws.com/1396623_5280ec7d863747b9ac8018b37f9ee8fb.html)
