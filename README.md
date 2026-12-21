# 🛒 ShopSmart Sales Data Analysis

An end-to-end retail data analytics project built using **MySQL**, **Python**, **Excel**, and **Tableau**. This repository covers relational database design, data quality checks, data cleaning, feature engineering, business question analysis, and interactive dashboard reporting across **10,000 orders**, **6,296 customers**, and **15 Indian cities**.

---

## 📌 Project Overview

**ShopSmart** is a multi-category retail business. The objective of this project is to build a reproducible analytics pipeline—from raw CSV ingestion in MySQL to executive visualization in Tableau—to answer key business questions:
1. Which product categories and product types drive the highest revenue and profit?
2. Which products suffer from weak profit margins and require pricing/cost review?
3. Which cities and customer demographics contribute the most value?
4. What share of orders are cancelled or returned, and what is the net revenue impact?
5. How do sales and profit margins trend over time, and what strategic actions should management take?

---

## 🛠️ Tech Stack & Pipeline Architecture

```text
Raw CSVs ──▶ MySQL (shopsmart_db) ──▶ Python (Pandas) ──▶ Excel & Summary CSVs ──▶ Tableau Dashboard
```

| Tool | Files | Role in Pipeline |
| :--- | :--- | :--- |
| **MySQL** | `sql data.sql`, `sql.py` | Relational schema creation (`customers`, `products`, `orders`), CSV loading, primary/foreign key constraints, and data integrity checks. |
| **Python** | `reterive.py`, `data cleaning.py`, `analysis.py`, `business question answer.py` | Database connection (`mysql.connector`), exploratory inspection, whitespace/date cleaning, table joins, KPI engineering, and business question analysis. |
| **Excel** | `ShopSmart.xlsx`, `cleaned_*.csv`, summary CSVs | Validation of merged master records and structured tabular reporting. |
| **Tableau** | `SHOPSMART.pdf` | 10-view interactive executive dashboard visualizing KPIs, margins, customer loyalty, order statuses, city performance, and monthly trends. |

---

## 📂 Repository Structure

```text
ShopSmart-Sales-Data-Analysis/
├── sql data.sql                   # Database schema, LOAD DATA INFILE, and SQL data quality queries
├── sql.py                         # MySQL connection & initial DataFrame extraction
├── reterive.py                    # Shape, column, data type, and summary statistics inspection
├── data cleaning.py               # String trimming, date parsing, table merges, and Excel export
├── analysis.py                    # Line-item sales, total cost, profit, and profit margin calculations
├── business question answer.py    # 8 core business analyses & CSV exports
├── cleaned_customers.csv          # Cleaned customer dimension table
├── cleaned_products.csv           # Cleaned product dimension table
├── cleaned_orders.csv             # Cleaned order fact table
├── sales.csv                      # Master joined analytical dataset
├── ShopSmart.xlsx                 # Consolidated Excel workbook for validation
├── SHOPSMART.pdf                  # 10-page Tableau dashboard export & insights
└── README.md                      # Project documentation
```

---

## 🗄️ Database Schema (`shopsmart_db`)

* **`customers`**: `customer_id` (PK), `customer_name`, `gender`, `age`, `city`, `state`
* **`products`**: `product_id` (PK), `product_name`, `category`, `unit_price`, `cost_price`
* **`orders`**: `order_id` (PK, `AUTO_INCREMENT`), `order_date`, `customer_id` (FK), `product_id` (FK), `quantity`, `discount`, `payment_mode`, `order_status`

---

## 📐 Key Analytical Metrics

Computed in Python (`data cleaning.py`, `analysis.py`, `business question answer.py`):

* **Sales Amount:** $\text{unit\_price} \times \text{quantity} \times (1 - \text{discount})$
* **Total Cost:** $\text{cost\_price} \times \text{quantity}$
* **Profit:** $\text{sales\_amount} - \text{total\_cost}$
* **Profit Margin (%):** $\left(\frac{\text{profit}}{\text{sales\_amount}}\right) \times 100$
* **Lost Order Flag (`is_lost`):** `order_status` in `["Cancelled", "Returned"]`

---

## 📊 Key Findings & Insights

### 1. Overall Business Performance
* **Total Orders:** `10,000` (Jan 2025 – 1 Dec 2026)
* **Unique Customers:** `6,296` across 15 cities
* **Gross Sales:** `₹1,347,531,791` (~₹1.35 Billion)
* **Gross Profit:** `₹339,372,809` (~₹339.4 Million | **~25.2% steady margin**)
* **Net Sales (Excluding Cancelled/Returned):** `₹810.8 Million`

### 2. Category & Product Profitability
* **Home Appliances** leads both revenue (`₹350.1M`) and profit (`₹89.0M`), followed by **Fashion** (`₹338.4M`), **Accessories** (`₹329.8M`), and **Electronics** (`₹329.3M`). All four categories sit near a **~25% margin**.
* Across 29 normalized product types, margins range from **22.2% to 28.2%**:
  * **Lowest Margins:** Speaker (`22.2%`), Vacuum Cleaner (`22.9%` on `₹70.2M` sales), and Handbag (`22.9%`).
  * **Highest Margins:** Sneakers (`28.2%`), Tablet (`27.1%`), and Refrigerator (`27.0%`).

### 3. Order Fulfillment Leakage (Critical Finding)
* **Cancelled (`20.33%`)** and **Returned (`19.67%`)** orders together account for **~40% of all orders** (~4,000 orders) and **39.8% of gross sales (`₹536.8M`)**, reducing realized net sales to `₹810.8M`.
* **Processing (`20.15%`)**, **Delivered (`19.93%`)**, and **Shipped (`19.92%`)** each represent ~20% of order volume.

### 4. Customer Loyalty & Regional Performance
* **Top Customer:** **Lakshmi Singh** (`customer_id: 8629`) leads both spend (`₹12,25,047`) and repeat frequency (`6 orders`), alongside repeat buyers Divya Patel, Kavya Reddy, and Meena Patel (`6 orders` each).
* **Top Cities:** **Coimbatore** leads in revenue (`₹10.16 Cr`), while **Kolkata** leads in order volume (`723 orders`). **Delhi** (`₹8.07 Cr`), **Ahmedabad** (`₹8.26 Cr`), and **Hyderabad** (`₹8.44 Cr`) are the lowest-revenue markets.
* **Demographics:** Male (`₹680.5M`) and Female (`₹667.0M`) revenue are nearly balanced; the **56+ age group** places the highest order volume (`2,127 orders`).

### 5. Monthly Sales Trends
* Full-month sales from Jan 2025 to Nov 2026 fluctuate stably between **₹5.12 Cr** (Jun 2026) and **₹6.51 Cr** (Apr 2025) with no strong upward/downward drift and a consistent **~25% margin**.
* **December 2026** reflects partial data (1 day / `₹21.1L`) and is excluded from trend comparisons.

---

## 💡 Strategic Recommendations

1. **Reduce Cancellations & Returns:** Conduct root-cause analysis by city, category, and payment mode to lower the combined lost-order rate from **~40% to under 25%**, and expedite pending (`Processing`) orders.
2. **Optimize Low-Margin Products:** Review supplier costs, pricing, and discounting for **Speaker**, **Vacuum Cleaner**, and **Handbag**.
3. **Accelerate Regional Growth:** Maintain strong performance in **Coimbatore** and **Kolkata** while launching targeted marketing campaigns in **Delhi**, **Ahmedabad**, and **Hyderabad**.
4. **Drive Repeat Purchases:** Introduce loyalty perks for top buyers and targeted retention offers to increase order frequency beyond the current 5–6 order ceiling.
5. **Track Net Sales Monthly:** Monitor net sales alongside gross sales and re-evaluate December 2026 once full-month data is captured.

---

## 🚀 How to Run This Project

1. **Database Setup:** Execute `sql data.sql` in MySQL Server to create `shopsmart_db`, build the tables, and load `customers.csv`, `products.csv`, and `orders.csv`.
2. **Configure Python Connection:** Update your MySQL credentials in `sql.py` (recommended via environment variables).
3. **Run Data Cleaning & Analysis:**
   ```bash
   pip install pandas mysql-connector-python openpyxl
   python "reterive.py"
   python "data cleaning.py"
   python "analysis.py"
   python "business question answer.py"
   ```
4. **Explore Visualizations:** Open `ShopSmart.xlsx` or the generated CSVs in **Tableau** to interact with the dashboard views (`SHOPSMART.pdf`).