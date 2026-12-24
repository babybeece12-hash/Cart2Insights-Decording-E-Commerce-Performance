# 🛒 Cart2Insights – E-Commerce Analytics Dashboard

## 1. Project Overview

**Cart2Insights** is an end-to-end E-Commerce Analytics project designed to analyze business performance, customer behavior, seller performance, sales trends, delivery efficiency and customer satisfaction.

The project uses Python, SQL and PostgreSQL for data processing and analysis, and Streamlit to build an interactive business analytics dashboard.

The primary goal is to transform raw e-commerce data into meaningful business insights and actionable recommendations that help businesses make data-driven decisions.

## 2. Business Objectives

- Analyze overall revenue, sales and order performance.
- Understand customer purchasing behavior and repeat purchases.
- Identify high-performing sellers and products.
- Evaluate delivery performance and shipping delays.
- Analyze customer reviews and satisfaction.
- Identify relationships between delivery experience and customer satisfaction.
- Provide actionable recommendations to improve business performance.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning and manipulation |
| Matplotlib & Seaborn | Data visualization |
| Jupyter Notebook | Exploratory and statistical analysis |
| PostgreSQL | Relational database management |
| SQLAlchemy | Python–PostgreSQL connectivity |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control and project hosting |

## 4. Dataset Description

The project uses nine interconnected Olist e-commerce datasets.

| Dataset | Description |
|---|---|
| Customers | Customer information and locations |
| Geolocation | Geographic coordinates and location details |
| Order Items | Products purchased, prices and freight values |
| Order Payments | Payment information |
| Order Reviews | Customer ratings and feedback |
| Orders | Order status and purchase/delivery timestamps |
| Products | Product information and categories |
| Sellers | Seller information and locations |
| Category Translation | Product category translations |

The datasets are related using primary and foreign keys to support relational SQL analysis.

**Note:** Raw and cleaned datasets are excluded from this GitHub repository because of file size and data-management considerations.

## 5. Project Workflow

The project follows an end-to-end data analytics workflow.

1. **Data Loading:** Load all nine raw CSV datasets into Python using Pandas.
2. **Data Cleaning:** Handle missing values, duplicates, inconsistent values and incorrect data types.
3. **Data Preprocessing:** Standardize columns and prepare datasets for analysis.
4. **Feature Engineering:** Create additional business metrics such as delivery days, delivery delays, customer spending and seller revenue.
5. **Database Creation:** Design relational tables with primary keys and foreign keys in PostgreSQL.
6. **SQL Analysis:** Perform business analysis using filtering, joins, aggregations, subqueries, CTEs and window functions.
7. **Exploratory Data Analysis:** Perform univariate, bivariate and multivariate analysis.
8. **Statistical Analysis:** Examine distributions, correlations and relationships between business variables.
9. **Dashboard Development:** Build an interactive Streamlit dashboard to present business performance and insights.
10. **Business Recommendations:** Convert analytical findings into actionable business strategies.

## 6. Feature Engineering

Additional features were created to improve business analysis.

| Feature | Business Purpose |
|---|---|
| Total Order Value | Understand order-level spending, including freight |
| Delivery Days | Measure delivery duration |
| Delivery Delay | Identify late deliveries |
| Customer Order Count | Identify repeat customers |
| Customer Total Spending | Understand customer value |
| Average Order Value | Measure average order spending |
| Seller Revenue | Evaluate seller contribution |
| Seller Order Count | Understand seller activity |
| Repeat Customer Indicator | Analyze customer retention |

These features help identify revenue patterns, customer purchasing behavior and operational performance.

## 7. Exploratory Data Analysis (EDA)

EDA was performed to understand the distribution, patterns and relationships within the datasets.

Major analysis areas include:

- Univariate analysis to understand individual variable distributions.
- Bivariate analysis to identify relationships between business variables.
- Multivariate analysis to examine multiple variables together.
- Correlation analysis to identify relationships between numerical features.
- Outlier analysis to identify unusual business values.
- Trend analysis to understand changes in sales and order performance.

## 8. SQL Analysis

PostgreSQL was used to answer business-related questions through:

- SELECT, WHERE and ORDER BY.
- GROUP BY and HAVING.
- Aggregate functions such as SUM, AVG and COUNT.
- INNER JOIN and LEFT JOIN.
- Subqueries.
- Common Table Expressions (CTEs).
- Window functions.

The SQL analysis focuses on revenue, customer behavior, seller performance, product performance, delivery efficiency and customer satisfaction.

## 9. Streamlit Dashboard

The interactive dashboard contains six major sections.

| Dashboard Section | Key Analysis |
|---|---|
| Business Overview | Total revenue, orders and overall business performance |
| Sales Analysis | Revenue trends and sales performance |
| Customer Analysis | Customer distribution, spending and repeat purchases |
| Seller/Product Analysis | Seller revenue and product performance |
| Delivery Analysis | Delivery duration and delayed orders |
| Customer Experience | Review scores and customer satisfaction |

The dashboard helps transform SQL query results into visual business insights.

## 10. Business Insights

The following are key business findings to validate against the final analytical results.

### 10.1 Delivery Performance

**Observation:** Delayed orders tend to receive lower review scores.

**Interpretation:** Delivery delays may negatively influence the overall customer experience and satisfaction.

**Business Impact:** Poor delivery performance can reduce customer trust, damage brand reputation and discourage repeat purchases.

### 10.2 Sales Performance

**Observation:** Revenue contribution may vary across product categories and time periods.

**Interpretation:** Certain categories or periods may contribute more significantly to overall business revenue.

**Business Impact:** Understanding revenue patterns helps businesses optimize inventory, plan promotions and allocate marketing budgets effectively.

### 10.3 Customer Behavior

**Observation:** Customer purchasing frequency and spending levels may vary across customer segments.

**Interpretation:** Some customers contribute more revenue through frequent purchases or higher order values.

**Business Impact:** Customer segmentation can help businesses develop targeted marketing campaigns, loyalty programs and personalized offers.

### 10.4 Seller Performance

**Observation:** Revenue contribution and order volume may vary significantly among sellers.

**Interpretation:** Some sellers may contribute more to overall marketplace performance than others.

**Business Impact:** Identifying high-performing sellers helps businesses develop seller partnerships, improve product availability and monitor underperforming sellers.

### 10.5 Product Performance

**Observation:** Product categories may differ in sales volume and revenue contribution.

**Interpretation:** Customer demand and purchasing preferences are not evenly distributed across categories.

**Business Impact:** Businesses can improve inventory planning, prioritize high-demand categories and optimize product promotion strategies.

### 10.6 Customer Experience

**Observation:** Customer review scores provide an indication of satisfaction with the purchasing experience.

**Interpretation:** Low review scores may highlight issues involving delivery, product quality or overall service.

**Business Impact:** Monitoring customer feedback helps businesses identify service issues, improve customer experience and strengthen customer retention.

## 11. Business Recommendations

Based on the analytical areas investigated, the following strategies can help improve e-commerce business performance.

| Business Area | Actionable Recommendation | Expected Business Benefit |
|---|---|---|
| Delivery | Improve logistics coordination and monitor delayed orders | Better delivery performance and customer satisfaction |
| Sales | Identify high-revenue categories and optimize promotions | Increased revenue opportunities |
| Customers | Introduce loyalty programs and targeted offers | Improved customer retention |
| Sellers | Monitor seller performance and support underperforming sellers | Improved marketplace efficiency |
| Products | Optimize inventory based on product demand | Reduced stock issues and better availability |
| Customer Experience | Monitor negative reviews and address recurring complaints | Improved customer trust and satisfaction |

## 12. Project Structure

```text
Cart2Insights/
│
├── app.py
├── Cart2Insights.ipynb
├── README.md
├── requirements.txt
└── .gitignore
```

- `app.py` – Streamlit dashboard application.
- `Cart2Insights.ipynb` – Data cleaning, feature engineering, EDA and statistical analysis.
- `README.md` – Project documentation and business findings.
- `requirements.txt` – Python dependencies.
- `.gitignore` – Excludes virtual environments, datasets and sensitive files.

## 13. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Cart2Insights.git
```

### Step 2: Navigate to the project directory

```bash
cd Cart2Insights
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure PostgreSQL

- Install and start PostgreSQL.
- Create the required project database.
- Configure your database connection credentials using environment variables.
- Ensure the database tables and datasets are available before running the dashboard.

Never commit database passwords or credentials to GitHub.

### Step 7: Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 14. Requirements

The project dependencies are maintained in `requirements.txt`.

```text
pandas
numpy
streamlit
sqlalchemy
psycopg2-binary
matplotlib
seaborn
```

## 15. Key Takeaways

Cart2Insights demonstrates how raw e-commerce data can be transformed into meaningful business intelligence using Python, SQL and data visualization.

The project brings together data cleaning, feature engineering, exploratory data analysis, statistical analysis, relational database management and interactive dashboard development.

By connecting analytical findings with actionable recommendations, the project supports better decisions related to revenue growth, customer retention, seller performance, delivery efficiency and customer satisfaction.

---

**Project Name:** Cart2Insights – E-Commerce Analytics Dashboard

**Domain:** E-Commerce / Business Analytics

**Tools:** Python | PostgreSQL | SQL | Streamlit | Pandas | Matplotlib | Seaborn | GitHub