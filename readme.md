# 👟 CEN445 - Adidas Sales Dashboard

## 📊 Project Description

This project is an interactive Exploratory Data Visualization Dashboard developed for the **CEN445 Introduction to Data Visualization** course (Fall 2025-26).

Built with Python and Streamlit, this application visualizes Adidas sales data across the United States. The dashboard aims to provide actionable insights into sales performance, regional trends, product positioning, and profitability through various interactive and advanced visualization techniques.

## 📂 Dataset Details

**Source:** [Link to Dataset Source, e.g., Kaggle]

**Context:** The dataset includes over 2,000 rows of sales data, featuring dimensions such as *Retailer, Invoice Date, Region, State, City, Product, Price per Unit, Units Sold, Total Sales, Operating Profit, and Sales Method*.

### Preprocessing Workflow

The raw data (`data.xlsx`) contained unstructured headers and offset rows.

A dedicated script (`data_preprocess.ipynb`) was used to clean the dataset. Key steps included:
- Removing the first 3 header rows.
- Reassigning correct column names.
- Handling missing values to generate the final `cleaned_data.csv` used in the application.

## 🛠️ Installation & Setup

To run this dashboard locally, follow these steps:

**1. Clone the Repository**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

**2. Install Dependencies**

Ensure you have Python installed, then install the required libraries:
```bash
pip install streamlit pandas plotly openpyxl
```

**3. Run the Application**
```bash
streamlit run app.py
```

## 📈 Visualizations Overview

The dashboard features 9 distinct visualization methods, designed to provide unique insights into the dataset:

-   **KPI Metrics:** Overview cards for Total Sales, Profit, Units Sold, and Margins.
-   **Icicle Chart (Advanced):** A hierarchical view of Sales flow: `Region > State > Retailer > Margin Group > Product`.
-   **Bubble Chart (Advanced):** Strategic product positioning analysis (Units Sold vs. Margin vs. Revenue).
-   **Correlation Heatmap (Advanced):** An analysis of the relationships between numerical variables (Price, Profit, Sales, etc.).
-   **Choropleth Map (Advanced):** Geographic distribution of sales intensity across US states.
-   **Stacked Bar Chart:** Distribution of sales methods across different regions.
-   **Box Plot:** Statistical distribution of product prices to identify outliers and ranges.
-   **Sankey Diagram (Advanced):** Flow analysis showing the movement from `Region → Retailer → Sales Method`.
-   **Time Series Line Chart:** Trends of Sales and Profit over the selected time period.
-   **Dual-Axis Combo Chart:** A comparative analysis of Monthly Sales vs. Operating Profit.

## 👥 Team Members & Contributions
*(This project was developed collaboratively. Specific contributions are listed below according to assignment guidelines.)*

| Student Name          | ID           | Key Contributions                                                                                                                                                                             |
| --------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Mustafa Emre Kalaycık** | 2019556034 | **Lead Developer & Analyst:** Handled Data Preprocessing (cleaning the raw Excel file via Jupyter Notebook). Designed the main dashboard layout and sidebar filters. Implemented the Icicle Chart, Bubble Chart, and Correlation Heatmap. |
| **Berat Erhan Şekeröz** | 2022555456 | **Geospatial & Statistical Analyst:** Developed the Choropleth Map to visualize sales intensity by state. Implemented the Stacked Bar Chart for regional sales method distribution and the Box Plot for price statistical analysis. |
| **Arda Yenisaraç**      | 2021555069 | **Flow & Temporal Analyst:** Created the Sankey Diagram to visualize the sales flow. Developed the Time Series Line Chart for trend analysis and the Dual-Axis Combo Chart to compare sales and profit performance over time. |

## 📁 File Structure
```
.
├── app.py                  # The main Streamlit application script.
├── data_preprocess.ipynb   # Jupyter Notebook containing the data cleaning steps.
├── cleaned_data.csv        # The preprocessed dataset used for the dashboard.
├── data.xlsx               # The raw data.
└── README.md               # Project documentation, setup guide, and contribution report.
```
---
**Course:** CEN445 Introduction to Data Visualization  
