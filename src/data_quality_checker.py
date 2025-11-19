import pandas as pd
import numpy as np
import os

class DataQualityChecker:
    def __init__(self, dataframe):
        self.df = dataframe
        self.report = {}

    def check_missing_values(self):
        """Check for missing values in all columns."""
        missing_data = self.df.isnull().sum()
        missing_percent = (missing_data / len(self.df)) * 100
        self.report['missing_values'] = pd.DataFrame({
            'Missing Count': missing_data,
            'Missing Percentage': missing_percent
        }).to_markdown()

    def check_duplicates(self):
        """Check for duplicate rows."""
        duplicate_count = self.df.duplicated().sum()
        self.report['duplicate_rows'] = duplicate_count

    def show_duplicates(self):
        """Shows the duplicated rows"""
        duplicate_mask = self.df.duplicated(keep='first')
        duplicated_rows = self.df[duplicate_mask]
        self.report['duplicate_count'] = len(duplicated_rows)
        self.report['duplicated_rows'] = duplicated_rows.to_markdown(index=False)

    def check_data_types(self):
        """Report the data types of each column."""
        self.report['data_types'] = self.df.dtypes.to_frame().to_markdown()

    def check_numeric_outliers(self, column, lower_percentile=0.01, upper_percentile=0.99):
        """Check for outliers in a numeric column using the IQR method."""
        # This is a more advanced check. We'll implement a simple version for now.
        Q1 = self.df[column].quantile(lower_percentile)
        Q3 = self.df[column].quantile(upper_percentile)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = self.df[(self.df[column] < lower_bound) | (self.df[column] > upper_bound)]
        self.report[f'outliers_{column}'] = {
            'count': len(outliers),
            'details': outliers[[column]].to_markdown()
        }

    def generate_report(self, report_name="data_quality_report.md"):
        """Generate a Markdown report from the collected checks."""
        report_path = os.path.join('reports', report_name)
        with open(report_path, 'w') as f:
            f.write("# Data Quality Report\n\n")
            f.write("## Missing Values\n\n")
            f.write(self.report.get('missing_values', 'N/A'))
            f.write(f"\n\n## Numbers of Duplicated Rows: {self.report.get('duplicate_rows', 'N/A')}\n\n")
            f.write("## Duplicated Rows:\n\n")
            f.write(self.report.get('duplicated_rows', 'N/A'))
            f.write("\n\n## Data Types\n\n")
            f.write(self.report.get('data_types', 'N/A'))

        print(f"Report generated: {report_path}")

# Example usage
if __name__ == "__main__":
    # Load your data
    df = pd.read_csv('data/sample_data.csv')

    # Initialize the checker
    checker = DataQualityChecker(df)

    # Run the checks
    checker.check_missing_values()
    checker.check_duplicates()
    checker.show_duplicates()
    checker.check_data_types()

    # Generate the report
    checker.generate_report()