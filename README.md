# Retail Sales & Customer Analytics using SQL

## 📌 Project Overview

This project analyzes retail sales data using PostgreSQL and advanced SQL to uncover insights into customer behavior, sales performance, product performance, payment patterns, and revenue trends.

The project also includes an interactive dashboard built using Python and Streamlit to visualize key business metrics and make analytical findings easier to understand.

## 🎯 Objectives

- Analyze customer purchasing behavior.
- Identify top-performing customers and products.
- Monitor revenue and monthly sales trends.
- Analyze order status and payment performance.
- Identify repeat customers and inactive customers.
- Perform advanced SQL analytics using window functions.

## 🛠️ Tech Stack

- **Database:** PostgreSQL
- **SQL:** Joins, Aggregations, CTEs, Subqueries, Window Functions
- **Programming:** Python, Pandas
- **Dashboard:** Streamlit, Plotly
- **Database Tool:** DBeaver
- **Version Control:** Git & GitHub

## 🗂️ Project Structure

```text
retail-sales-customer-analytics-sql/
│
├── dashboard/
│   ├── app.py
│   ├── db_connection.py
│   └── requirements.txt
│
├── data/
│   ├── customers.csv
│   ├── orders.csv
│   ├── order_items.csv
│   ├── products.csv
│   └── payments.csv
│
├── queries/
│   ├── 01_data_profiling.sql
│   ├── 02_customer_analysis.sql
│   ├── 03_sales_analysis.sql
│   ├── 04_product_analysis.sql
│   ├── 05_payment_analysis.sql
│   └── 06_advanced_analytics.sql
│
├── schema/
│   └── 01_create_tables.sql
│
└── README.md
```

## 🗄️ Database Schema

The project uses a relational database consisting of five tables:

| Table | Description |
|---|---|
| `customers` | Customer demographic and location information |
| `products` | Product details, categories and pricing |
| `orders` | Customer orders and order status information |
| `order_items` | Product-level details for each order |
| `payments` | Payment transactions and payment status |

Relationships between tables are established using primary keys and foreign keys to maintain referential integrity.

## 📊 SQL Analysis

### Customer Analytics
- Customer purchase history
- Top customers by revenue
- Customer order frequency
- Repeat vs. one-time customers
- Customers who have never placed orders
- Inactive customers with previous purchase history

### Sales Analytics
- Total revenue and order metrics
- Average order value (AOV)
- Monthly revenue trends
- Month-over-month growth
- Sales by city
- Order status analysis

### Product Analytics
- Top-performing products by revenue
- Revenue by product category
- Product sales performance
- Products with no sales

### Payment Analytics
- Payment status distribution
- Payment method analysis
- Failed payment analysis
- Multiple payment attempts

### Advanced SQL Analytics
- `RANK()`
- `DENSE_RANK()`
- `ROW_NUMBER()`
- Window functions
- Running total of revenue
- Top products by category
- Above-average customer revenue analysis

## 📈 Dashboard

An interactive dashboard developed using Streamlit and Plotly to visualize retail business metrics, including:

- Revenue performance
- Order trends
- Customer analytics
- Product performance
- Payment analytics

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Aditya787/retail-sales-customer-analytics-sql.git

cd retail-sales-customer-analytics-sql
```

### 2. Set up PostgreSQL

- Install PostgreSQL.
- Create a database for the project.
- Execute the SQL script located in `schema/01_create_tables.sql`.

### 3. Load the dataset

Import the CSV files from the `data/` folder into their respective PostgreSQL tables.

### 4. Configure database credentials

Create a `.env` file inside the `dashboard/` directory.

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
```

**Never commit your `.env` file or database credentials to GitHub.**

### 5. Install dependencies

```bash
cd dashboard

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 💡 Skills Demonstrated

- Relational database design
- SQL-based data analysis
- Data profiling and validation
- Complex joins and aggregations
- Window functions
- Business KPI analysis
- PostgreSQL
- Python data analysis
- Dashboard development
- Git version control

## 👨‍💻 Author

**Aditya**

Data Engineering | SQL | PostgreSQL | Python | Analytics

GitHub: [Aditya787](https://github.com/Aditya787)
