# HR Data Cleaning Project

## About the Project
This is a beginner data cleaning project using Python and pandas to prepare an HR dataset for analysis. The goal was to identify data quality issues, clean the data where appropriate, and validate the results.
NOTE: Please use this link if you face issues with loading Jupyter Notebook: https://nbviewer.org/github/simranbassan/HR-Data-Cleaning-Project/tree/main/
## Dataset
- 1,020 employee records
- 12 columns
- Employee-related information including age, department, salary, joining date, performance score and remote-work status.

## Tools Used
- Python
- Pandas
- Jupyter Notebook

## Data Cleaning Process
- Inspected dataset structure and data quality.
- Identified and investigated missing values.
- Filled missing salaries using the median.
- Investigated missing ages and left them unchanged where reliable information was unavailable.
- Corrected negative phone-number values and converted them to text.
- Converted joining dates to datetime format.
- Checked email formats.
- Checked duplicate records and Employee IDs.
- Validated the cleaned dataset.

## Key Findings
- 211 missing Age values.
- 24 missing Salary values.
- 92 phone numbers had fewer than 10 digits after removing negative signs.
- No duplicate rows or Employee IDs were found.
- All joining dates were successfully converted.

## Files
- `HR_data_cleaning_process.ipynb` – documented cleaning process and analysis.
- `Messy_Employee_dataset.csv` – original dataset.
- `Cleaned_Employee_Dataset.csv` – cleaned dataset.
- 'HR Data Collection and Preparation Report'

## Conclusion
This project helped me practise data inspection, cleaning, validation and documentation using Python. It also helped me understand why data should not be modified without a reliable basis.
