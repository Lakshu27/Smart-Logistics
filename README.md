# 🚚 Smart Logistics Management & Analytics Platform

A full-stack logistics analytics application built using **Python**, **MySQL**, and **Streamlit** that provides real-time shipment tracking, operational KPIs, courier performance analysis, and warehouse insights.

---

# 📌 Features

- Real-time shipment monitoring
- KPI dashboards and analytics
- Courier performance tracking
- Route and delivery analysis
- Cost analytics and reporting
- Warehouse traffic insights
- Shipment search and filtering
- Cancellation trend analysis
- Interactive Streamlit dashboards
- MySQL database integration

---

# 📁 Project Structure

```bash
smart_logistics/
│
├── app.py
├── db.py
├── load_data.py
├── requirements.txt
│
├── data_generation/
│   └── generate_data.py
│
├── data/
│   ├── courier_staff.csv
│   ├── routes.csv
│   ├── warehouses.csv
│   ├── shipments.csv
│   ├── shipment_tracking.csv
│   └── costs.csv
│
├── sql/
│   └── schema.sql
│
└── pages/
    ├── overview.py
    ├── shipment_search.py
    ├── kpi_dashboard.py
    ├── delivery_performance.py
    ├── courier_performance.py
    ├── cost_analytics.py
    ├── cancellation_analysis.py
    └── warehouse_insights.py
```

---

# ⚙️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend scripting |
| Streamlit | Dashboard UI |
| MySQL | Database |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Plotly | Interactive charts |
| Faker | Sample data generation |

---

# 🚀 Installation & Setup

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/Smart-Logistics.git
cd Smart-Logistics
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure MySQL

Update MySQL credentials in:

- `db.py`
- `load_data.py`

Example:

```python
password = "your_mysql_password"
```

---

## 5️⃣ Create Database Tables

Run:

```bash
mysql -u root -p < sql/schema.sql
```

---

## 6️⃣ Generate Sample Data

```bash
python data_generation/generate_data.py
```

This generates CSV datasets inside the `data/` folder.

---

## 7️⃣ Load Data into MySQL

```bash
python load_data.py
```

---

## 8️⃣ Run the Streamlit Application

```bash
streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

# 📊 Dashboard Modules

| Module | Description |
|--------|-------------|
| Overview Dashboard | Shipment summaries and status metrics |
| Shipment Search | Search and filter shipment records |
| KPI Dashboard | Business KPIs and trend analytics |
| Delivery Performance | Route and delay analysis |
| Courier Performance | Courier efficiency metrics |
| Cost Analytics | Cost breakdown and comparisons |
| Cancellation Analysis | Cancellation patterns and insights |
| Warehouse Insights | Warehouse utilization and traffic |

---

# 🧠 Skills Demonstrated

- Python programming
- Data analytics
- SQL and database design
- Streamlit dashboard development
- ETL and CSV data loading
- Data visualization
- Business KPI reporting

---

# 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| MySQL connection error | Verify MySQL service and credentials |
| Streamlit not found | Activate virtual environment |
| Blank dashboard charts | Ensure data is loaded correctly |
| ModuleNotFoundError | Install dependencies again |

---

# 📌 Future Improvements

- Authentication system
- Live API integration
- Real-time tracking updates
- Docker deployment
- Machine learning delivery prediction
- Role-based access control

---

# 👨‍💻 Author

**Lakshana Murugesan**

---

# ⭐ GitHub

If you like this project, give it a ⭐ on GitHub.