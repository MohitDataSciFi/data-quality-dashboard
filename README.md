# data-quality-dashboard

A lightweight, terminal-based tool for instantly assessing dataset health through null percentages, data types, and outlier detection.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

## Overview

Data quality issues—missing values, incorrect types, and outliers—are the most common obstacles to reliable analysis. Manually inspecting these aspects in large datasets is tedious, error-prone, and time-consuming. `data-quality-dashboard` solves this by providing a single, fast command that summarizes these critical metrics in a clean, readable format. It's designed for data scientists, analysts, and engineers who need a quick sanity check before diving into deeper work.

## Features

- **Null Analysis:** Calculates and displays the percentage of missing values for every column.
- **Data Type Detection:** Automatically identifies and reports the data type (e.g., int, float, object, datetime) for each column.
- **Outlier Detection:** Uses the Interquartile Range (IQR) method to flag columns with potential outliers and reports the count.
- **Clean Terminal Output:** Formats results in a structured, easy-to-scan table directly in your console.
- **CSV Support:** Works out-of-the-box with standard CSV files.
- **Zero Configuration:** No config files or complex setup—just point it at your data.

## Requirements

- **Python:** 3.8 or higher
- **Pandas:** For data loading and manipulation
- **NumPy:** For numerical operations and outlier calculations

## Installation

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/your-username/data-quality-dashboard.git
cd data-quality-dashboard
pip install -r requirements.txt
```

## Usage

Run the dashboard by providing the path to your CSV file:

```bash
python src/main.py path/to/your/dataset.csv
```

For a quick test, you can use the included sample dataset:

```bash
python src/main.py sample_data.csv
```

## Example Output

```
============================================================
        DATA QUALITY DASHBOARD - sample_data.csv
============================================================

Column Name          | Data Type   | Null %   | Outliers
---------------------|-------------|----------|---------
customer_id          | int64       | 0.0%     | 0
age                  | int64       | 2.5%     | 12
income               | float64     | 8.1%     | 5
signup_date          | datetime64  | 1.2%     | 0
email                | object      | 15.3%    | 0
purchase_amount      | float64     | 0.0%     | 23
region               | object      | 3.4%     | 0

------------------------------------------------------------
Summary: 7 columns analyzed. 4 columns contain nulls.
        3 columns have potential outliers.
------------------------------------------------------------
```

## Contributing

Contributions are welcome! If you have ideas for new features, find a bug, or want to improve the documentation, please open an issue or submit a pull request. For major changes, please discuss them in an issue first to ensure alignment with the project's direction.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.