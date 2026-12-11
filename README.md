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
