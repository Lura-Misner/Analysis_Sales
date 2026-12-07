# Superstore Dataset: Business Analysis

## Project Overview

This project explores sales, profitability, customer behavior, product performance, returns, and shipping patterns using the Sample Superstore dataset.
The original Excel data was imported into a MySQL database, organized into relational tables, and analyzed using SQL and Python. Python and pandas were also used to perform additional analysis and prepare datasets for visualization.
Tableau was used to develop interactive dashboards that highlight business trends, identify areas of concern, and communicate findings through visual analysis.
The overall goal was to transform raw sales data into meaningful business insights while demonstrating skills in data preparation, database design, SQL querying, Python analysis, and data visualization.

## Project Objectives

The analysis focused on answering several key business questions:
* **Sales and Profitability:** How do sales and profit vary across product categories, subcategories, regions, and time periods?
* **Discounting:** How are discounts associated with profit margins, and where might discounting be contributing to losses?
* **Product Performance:** Which products generate the highest and lowest profits, and are there specific products or regions that warrant further investigation?
* **Customer Behavior:** How do purchasing frequency, spending patterns, and customer concentration affect overall revenue and profitability?
* **Returns:** How do return rates vary across regions, categories, and subcategories?
* **Shipping:** How do shipping methods compare in terms of shipping time, order volume, and profitability?

## Tools & Technologies

* **DrawDB:** Planned and designed the relational database schema. A schema diagram is included in the repository.
* **MySQL:** Created and maintained the relational database, including table structures, relationships, and SQL queries.
* **MySQL Workbench:** Managed the database, executed SQL queries, and investigated and validated data throughout the project.
* **Python:** Connected to the MySQL database, retrieved data, and performed additional analysis.
* **Pandas:** Manipulated, grouped, and analyzed datasets, then exported results to CSV files for visualization.
* **Tableau:** Created visualizations and interactive dashboards to communicate findings and explore business trends.

## Database Design

The original Sample Superstore Excel workbook contained three sheets:
* **Orders:** 10,194 rows
* **People:** 4 rows
* **Returns:** 296 rows
The data was imported into MySQL and reorganized into six relational tables:

| Table | Records | Description |
|---|---:|---|
| Customer | 800 | Customer information |
| Managers | 4 | Regional manager information |
| Products | 1,894 | Product information |
| Orders | 5,111 | Order-level information |
| Returns | 296 | Returned order information |
| OrderItems | 10,194 | Individual order items and associated sales details |

The database structure uses relationships between customers, orders, products, managers, and returns to reduce redundant information and support more flexible analysis.

![Database Schema](Schema.png)

A database schema diagram created in DrawDB is included in the repository.

## Data Preparation & Validation

The original data was reviewed and cleaned during the import and database organization process to improve consistency and ensure the tables could be reliably joined for analysis.

Several data integrity checks and corrections were performed:
* **Customer records:** Identified duplicate customer records for Harry Olson, who appeared under five different customer IDs. These records were consolidated under a single customer ID.
* **Product records:** Checked product IDs and names within each subcategory to identify potential duplicates and ensure products were consistently represented in the database.
* **Table relationships:** Validated the relationships between the six tables and checked for orphaned records. No orders, products, or returns were left without their corresponding records.
* **Record counts:** Compared the imported and reorganized data against the original workbook to verify that the expected number of records was retained.

The OrderItems table stores individual line items rather than treating each order as a single record. Location information was also retained at this level because some orders contained items associated with multiple destinations.

## Data Analysis

SQL was used to query the relational database and investigate trends across sales, profitability, products, customers, returns, and shipping. Queries included aggregations, joins, calculated metrics, and comparisons across different business dimensions.
Python and pandas were used to perform additional analysis, including customer spending patterns, purchasing frequency, and shipping performance. The resulting datasets were exported to CSV files for use in Tableau.
The analysis was organized around the business questions outlined in the project objectives, with additional investigation performed when initial results revealed unusual trends or areas worth exploring further.

## Key Findings

### Sales & Profitability
* **Category profitability varied significantly:** Technology and Office Supplies generated similar profit margins of 17.45% and 17.22%, respectively, while Furniture had a much lower margin of just 2.61%, despite generating over $750,000 in sales.
* **Overall performance:** The business generated approximately \$2.33 million in sales and \$292,297 in profit, resulting in an overall profit margin of 12.56%.

### Discounting & Product Performance
* **Discounting and profitability:** Higher discounts were generally associated with lower profit margins, particularly in Furniture and Office Supplies. Furniture margins declined sharply beyond 10% discounts, with margins turning negative at 30% and above. Technology was more resilient, maintaining positive margins through 30% discounts, although observations at that level were limited.
* **Furniture product performance:** Tables and Bookcases were consistently unprofitable, contributing to Furniture's notably low overall profit margin. These subcategories stood out as areas warranting further investigation.
* **Product-level performance:** The Lexmark MX611dhe Monochrome Laser Printer was a notable example of a product-level loss, recording a -133.3% profit margin in April 2026 after a 70% discount. All units sold that month were part of a single transaction, highlighting the potential impact of individual sales decisions.

### Customer Behavior
* **Repeat purchasing:** 788 of 800 customers (98.5%) made multiple purchases during the observation period, with an average of 6.39 orders per customer.
* **Revenue concentration:** The top 10% of customers accounted for 30.87% of total revenue, while the top 20% accounted for 48.29%, showing that a relatively small portion of customers contributed a substantial share of sales.
* **Customer profitability:** Spending and profitability varied considerably across customers. Some high-spending customers generated losses, demonstrating that higher sales do not necessarily translate into higher profitability.

### Returns
* **Regional differences:** The West had a return rate of 11.56%, considerably higher than the other regions, which ranged from 2.92% to 3.31%. This elevated rate appeared across multiple product categories rather than being isolated to one category.
* **Subcategory differences:** Return rates varied across product subcategories, with Machines having the highest rate at approximately 11.4% and Tables following at 9.55%. 

### Shipping
* **Shipping times:** Average order-to-shipment time was approximately 3.96 days. Standard Class was the most frequently used shipping method, accounting for approximately 60% of orders, with an average of about 5 days.
* **Shipping profitability:** Profit margins were relatively consistent across shipping methods, ranging from 12.20% for Standard Class to 13.93% for First Class, suggesting little variation in profitability between methods.

## Tableau Dashboards
The project includes four interactive Tableau dashboards designed to explore different aspects of the Superstore dataset:

Clicking any screenshot below will take you to the interactive workbook on Tableau Public.

### Sales & Profitability Overview
[![Sales & Profitability Overview](tableau/screenshots/sales_and_profit_dashboard.png)](https://public.tableau.com/app/profile/luram/viz/SampleSuperstoreSalesBusinessAnalysis/SalesProfOverview)

Explores overall sales and profit trends, category performance, and the relationship between discounting and profitability.

### Customer Analysis
[![Customer Analysis](tableau/screenshots/customer_dashboard.png)](https://public.tableau.com/app/profile/luram/viz/SampleSuperstoreSalesBusinessAnalysis/SalesProfOverview)

Examines customer spending patterns, profitability, and revenue concentration to identify trends in customer value and purchasing behavior.


### Returns Analysis
[![Returns Analysis](tableau/screenshots/returns_dashboard.png)](https://public.tableau.com/app/profile/luram/viz/SampleSuperstoreSalesBusinessAnalysis/SalesProfOverview)

Compares return rates across regions, categories, and subcategories to highlight areas with elevated return activity.


### Shipping Analysis
[![Shipping Analysis](tableau/screenshots/shipping_dashboard.png)](https://public.tableau.com/app/profile/luram/viz/SampleSuperstoreSalesBusinessAnalysis/SalesProfOverview)

Explores shipping methods, order processing times, and profitability across different shipping options.

## Limitations
A few limitations of the dataset and analysis should be considered when interpreting the findings:
* **Dataset Scope:** The analysis uses the Sample Superstore dataset, which represents a limited period and may not reflect broader or current business conditions.
* **Return Data:** The returns dataset identifies returned orders rather than individual returned products or refund amounts. As a result, all items within a returned order were treated as returned for item-level return analysis. Returns were also analyzed separately from profitability, as their direct financial impact could not be determined.
* **Discount Analysis:** Relationships between discounts and profitability are observational and do not establish causation. Some higher discount ranges also contain relatively few transactions, limiting the conclusions that can be drawn from them.
* **Customer Analysis:** Customer purchasing behavior is limited to the period covered by the dataset, so repeat purchases should not be interpreted as evidence of long-term customer retention.
* **Shipping Analysis:** Processing time was measured using the difference between order date and ship date. This does not represent the time required for delivery to the customer.

## Project Structure
The repository is organized into the following directories and files:

* **data/** – Contains the original Excel dataset and CSV files exported during analysis.
* **python/** – Contains Python scripts used for data import, database preparation, and analysis.
* **sql/** – Contains SQL queries used for data exploration and analysis.
* **tableau/** – Contains the Tableau workbook and screenshots of the completed dashboards.
* **Final Analysis Report.pdf** – Provides a detailed overview of the analysis, findings, and recommendations.
* **README.md** – Project documentation
* **requirements.txt** – Required Python packages
* **schema.png** – Shows the relational database structure and table relationships.

## Viewing the Analysis
The completed analysis can be explored through the following resources:
* **Tableau Dashboards:** Interactive dashboards are available through Tableau Public. See the Tableau Dashboards section above.
* **Final Analysis Report:** The Final Analysis Report.pdf file in the project directory provides a detailed explanation of the methodology, findings, and recommendations.

## Running the Project Locally

To run the Python scripts and connect to the MySQL database, the following steps are required:

1. **Clone the Repository**

       Clone the repository to your local machine and navigate to the project directory.

2. **Install Python Dependencies**

       Install the required packages using the included requirements.txt file:
            pip install -r requirements.txt

3. **Configure Database Credentials**

        In the python/ directory, make a copy of config_example.py and rename the copy to config.py. Update the connection settings in config.py with your own MySQL credentials.
        The actual config.py file is excluded from the repository to protect sensitive information.

4. **Create the Database and Tables**

        Run database.py in the python/ directory. This script creates the MySQL database and its tables using the SQL files included in the project.

5. **Import and Analyze the Data**

        Run the remaining Python scripts as needed to import and process the dataset. The SQL files in the sql/ directory contain the queries used throughout the analysis and can be reviewed separately.

### Optional: Regenerate Analysis Exports
    Run pandas_analysis.py in the python/ directory to regenerate the CSV files used for the Tableau analysis. Existing exports are already included in the data/ directory.