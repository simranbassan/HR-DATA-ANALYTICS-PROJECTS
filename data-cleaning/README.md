# HR Data Cleaning Project

## Overview
This is a beginner-level HR data cleaning project using Python and pandas. The aim was to inspect an employee dataset, identify data-quality issues, make corrections only where the available information supported them, and export a cleaned dataset for further analysis.

## Dataset
- 1,020 employee records
- 12 columns
- Includes employee age, department-region, salary, joining date, performance rating and remote-work status.

## Tools
- Python
- Pandas
- Jupyter Notebook

## Cleaning workflow
1. Inspected the dataset structure, data types, missing values, duplicates and value distributions.
2. Investigated missing age and salary values.
3. Filled missing salary values using the median.
4. Left missing ages unchanged because the correct ages could not be established from the available data.
5. Converted joining dates to datetime values.
6. Converted phone numbers to text and removed negative signs; this corrects the sign but does not restore missing digits.
7. Checked email patterns, duplicate rows and duplicate employee IDs.
8. Exported the cleaned data to a separate CSV file without overwriting the original input.

## Findings
- 211 age values were missing and were left missing.
- 24 salary values were missing in the original dataset and were filled using the median.
- 92 phone values were shorter than 10 digits after removing negative signs; their missing digits could not be reliably reconstructed.
- No duplicate rows or duplicate Employee IDs were found.
- Joining dates were converted to datetime format.

## Files
- [Cleaning notebook](HR_data_cleaning-process.ipynb) — inspection, cleaning and validation steps.
- [Original dataset](Messy_Employee_dataset.csv) — input data before cleaning.
- [Cleaned dataset](Cleaned_Employee_Dataset.csv) — output used in the Week 2 analysis.
- [Data collection and preparation report](HR%20Data%20Collection%20and%20Preparation%20Report%20(2).docx) — supporting report.

## How to reproduce
1. Download the files in this folder.
2. Keep `Messy_Employee_dataset.csv` in the notebook's working directory.
3. Open the notebook in Jupyter or Google Colab.
4. Run the cells from top to bottom.
5. The final export cell creates `Cleaned_Employee_Dataset.csv`.

## Limitations
The project does not guess missing ages or reconstruct incomplete phone numbers. Median imputation changes the missing salary values and should be considered when interpreting later analysis. The cleaned dataset is a prepared version of the original, not proof that every underlying data issue has been resolved.
