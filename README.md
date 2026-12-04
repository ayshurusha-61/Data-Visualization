# Sales Data Visualization Dashboard

## About the Project
This project focuses on analyzing sales data and presenting it through different visualizations using Python. It includes monthly sales summaries, category-wise sales analysis, and a dashboard containing four charts.

## Why This Project?
The purpose of this project is to understand sales data more clearly through visual representation. Instead of looking only at numbers, charts help identify sales patterns, compare product categories, and understand the relationship between sales and orders.

## Tools and Libraries Used
- Python
- Pandas – for data handling and analysis
- NumPy – for generating sample data
- Matplotlib – for creating charts and visualizations

## Dataset
The dataset is created using Python with randomly generated values.

It contains the following columns:
- **Month:** Month from January to December.
- **Category:** Product category such as Electronics, Fashion, Home, and Beauty.
- **Sales:** Randomly generated sales values.
- **Orders:** Randomly generated order counts.

A fixed random seed is used so that the same sample data is generated whenever the code runs.

## What This Project Does
1. Creates sample sales data for 12 months and 4 product categories.
2. Calculates monthly total sales and orders.
3. Calculates average sales and orders for each category.
4. Creates a dashboard with four different visualizations.
5. Displays the results using tables and charts.

## Visualizations

### 1. Sales Dashboard
The dashboard contains four charts:

- **Total Sales by Category:** Compares total sales across product categories.
- **Monthly Sales Trend:** Displays sales values across the months.
- **Sales Share by Category:** Shows the percentage contribution of each category.
- **Correlation Heatmap:** Displays the correlation between sales and orders.

![Sales Dashboard](Sales%20Dashboard.jpeg)

### 2. Monthly Sales Summary
Displays the total sales and number of orders for each month.

![Monthly Sales Summary](Monthly%20Sales%20Summary.jpeg)

### 3. Category Average Summary
Displays the average sales and orders for each product category.

![Category Average Summary](Category%20Average%20Summary.jpeg)

## How to Run the Project

1. Clone or download this repository.
2. Make sure Python is installed on your system.
3. Install the required libraries:

   `pip install pandas numpy matplotlib`

4. Run the Python file:

   `python "Data Visualization.py"`

5. The summary tables will be displayed in the output, followed by the sales dashboard.

## Project Structure

    Sales-Data-Visualization/
    │
    ├── Data Visualization.py
    ├── Sales Dashboard.jpeg
    ├── Monthly Sales Summary.jpeg
    ├── Category Average Summary.jpeg
    └── README.md

## Conclusion
This project demonstrates how Python can be used to organize, analyze, and visualize sales data. The tables and dashboard make it easier to compare categories, observe sales patterns, and understand the relationship between sales and orders.
