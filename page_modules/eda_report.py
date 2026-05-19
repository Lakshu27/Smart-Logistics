"""page_modules/eda_report.py — EDA & Null Handling Report"""

import streamlit as st
import pandas as pd
from db import run_query


def show():
    st.title("🔬 EDA & Null Handling Report")
    st.markdown("Exploratory Data Analysis — data shape, null fills, and value distributions.")
    st.divider()

    # ── 1. TABLE SHAPES ──────────────────────────────────────────────────────
    st.subheader("📐 Table Shapes")

    shapes = {
        "courier_staff":     run_query("SELECT COUNT(*) AS rows, 4 AS cols FROM courier_staff").iloc[0],
        "routes":            run_query("SELECT COUNT(*) AS rows, 5 AS cols FROM routes").iloc[0],
        "warehouses":        run_query("SELECT COUNT(*) AS rows, 4 AS cols FROM warehouses").iloc[0],
        "shipments":         run_query("SELECT COUNT(*) AS rows, 8 AS cols FROM shipments").iloc[0],
        "shipment_tracking": run_query("SELECT COUNT(*) AS rows, 4 AS cols FROM shipment_tracking").iloc[0],
        "costs":             run_query("SELECT COUNT(*) AS rows, 4 AS cols FROM costs").iloc[0],
    }

    shape_df = pd.DataFrame([
        {"Table": t, "Rows": int(v["rows"]), "Columns": int(v["cols"])}
        for t, v in shapes.items()
    ])
    st.dataframe(shape_df, use_container_width=True, hide_index=True)

    st.divider()

    # ── 2. NULL HANDLING — NUMERIC ────────────────────────────────────────────
    st.subheader("🔢 Numeric Nulls → Filled with Median")
    st.caption("These columns had numeric nulls filled with their median value during load.")

    numeric_fills = [
        {"Column": "fuel_cost",      "Table": "costs",          "Median Used": 54.97},
        {"Column": "labor_cost",     "Table": "costs",          "Median Used": 84.99},
        {"Column": "misc_cost",      "Table": "costs",          "Median Used": 27.58},
        {"Column": "weight",         "Table": "shipments",      "Median Used": 25.18},
        {"Column": "distance_km",    "Table": "routes",         "Median Used": 1037.36},
        {"Column": "avg_time_hours", "Table": "routes",         "Median Used": 22.80},
        {"Column": "rating",         "Table": "courier_staff",  "Median Used": 4.00},
        {"Column": "capacity",       "Table": "warehouses",     "Median Used": 5449.00},
    ]
    st.dataframe(pd.DataFrame(numeric_fills), use_container_width=True, hide_index=True)

    st.divider()

    # ── 3. NULL HANDLING — TEXT ───────────────────────────────────────────────
    st.subheader("📝 Text Nulls → Filled with 'Unknown'")
    st.caption("These columns had text nulls replaced with 'Unknown' during load.")

    text_fills = [
        {"Column": "name",         "Table": "courier_staff"},
        {"Column": "vehicle_type", "Table": "courier_staff"},
        {"Column": "origin",       "Table": "shipments"},
        {"Column": "destination",  "Table": "shipments"},
        {"Column": "status",       "Table": "shipments"},
    ]
    st.dataframe(pd.DataFrame(text_fills), use_container_width=True, hide_index=True)

    st.divider()

    # ── 4. SPECIAL CASE ───────────────────────────────────────────────────────
    st.subheader("📅 Special Case — Kept as NULL")

    null_df = run_query("SELECT COUNT(*) AS total, SUM(CASE WHEN delivery_date IS NULL THEN 1 ELSE 0 END) AS nulls FROM shipments")
    total = int(null_df.iloc[0]["total"])
    nulls = int(null_df.iloc[0]["nulls"])
    pct   = nulls / total * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Shipments",    f"{total:,}")
    col2.metric("delivery_date NULLs", f"{nulls:,}")
    col3.metric("% NULL",             f"{pct:.1f}%")

    st.info("📅 **delivery_date** nulls are kept as NULL — a shipment that is not yet delivered genuinely has no delivery date. Filling it would be incorrect.")

    st.divider()

    # ── 5. NUMERIC DISTRIBUTIONS ──────────────────────────────────────────────
    st.subheader("📊 Numeric Stats per Table")

    tab1, tab2, tab3, tab4 = st.tabs(["💰 Costs", "📦 Shipments", "🛣️ Routes", "👤 Couriers"])

    with tab1:
        df = run_query("SELECT fuel_cost, labor_cost, misc_cost FROM costs")
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.bar_chart(df[["fuel_cost", "labor_cost", "misc_cost"]].mean().rename("Average Cost (₹)"))

    with tab2:
        df = run_query("SELECT weight FROM shipments")
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.bar_chart(df["weight"].value_counts().sort_index().head(30).rename("Weight Distribution"))

    with tab3:
        df = run_query("SELECT distance_km, avg_time_hours FROM routes")
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.bar_chart(df[["distance_km", "avg_time_hours"]].mean().rename("Route Averages"))

    with tab4:
        df = run_query("SELECT rating FROM courier_staff")
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.bar_chart(df["rating"].value_counts().sort_index().rename("Rating Distribution"))

    st.divider()

    # ── 6. CATEGORICAL UNIQUE COUNTS ─────────────────────────────────────────
    st.subheader("🏷️ Categorical Unique Counts")

    cat_data = [
        {"Column": "status",       "Table": "shipments",      "Unique Values": run_query("SELECT COUNT(DISTINCT status) AS n FROM shipments").iloc[0]["n"]},
        {"Column": "origin",       "Table": "shipments",      "Unique Values": run_query("SELECT COUNT(DISTINCT origin) AS n FROM shipments").iloc[0]["n"]},
        {"Column": "destination",  "Table": "shipments",      "Unique Values": run_query("SELECT COUNT(DISTINCT destination) AS n FROM shipments").iloc[0]["n"]},
        {"Column": "vehicle_type", "Table": "courier_staff",  "Unique Values": run_query("SELECT COUNT(DISTINCT vehicle_type) AS n FROM courier_staff").iloc[0]["n"]},
        {"Column": "state",        "Table": "warehouses",     "Unique Values": run_query("SELECT COUNT(DISTINCT state) AS n FROM warehouses").iloc[0]["n"]},
        {"Column": "status",       "Table": "shipment_tracking", "Unique Values": run_query("SELECT COUNT(DISTINCT status) AS n FROM shipment_tracking").iloc[0]["n"]},
    ]
    st.dataframe(pd.DataFrame(cat_data), use_container_width=True, hide_index=True)

    # ── Status breakdown ──────────────────────────────────────────────────────
    st.subheader("📦 Shipment Status Breakdown")
    status_df = run_query("SELECT status, COUNT(*) AS count FROM shipments GROUP BY status ORDER BY count DESC")
    st.bar_chart(status_df.set_index("status")["count"])

    st.subheader("🚗 Vehicle Type Breakdown")
    veh_df = run_query("SELECT vehicle_type, COUNT(*) AS count FROM courier_staff GROUP BY vehicle_type ORDER BY count DESC")
    st.bar_chart(veh_df.set_index("vehicle_type")["count"])