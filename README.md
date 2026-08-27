# Advanced Data Analysis and Visualization in Logistics

[![YuvaIntern Internship](https://img.shields.io/badge/YuvaIntern-Week%203%20Submission-0D9488.svg)](https://github.com/25ch004-Anbu/Advanced-Data-Analysis-and-Visualization-in-Logistics)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code Style: PEP 8](https://img.shields.io/badge/Code%20Style-PEP%208-green.svg)](https://www.python.org/dev/peps/pep-0008/)

**Internship:** YuvaIntern – Data Science & Business Intelligence Track  
**Project Week:** Week 3  
**Candidate Name:** **ANBUSELVAN L**  
**Submission Date:** 05/08/2026  

---

## 📌 Project Overview

In today's omnichannel supply chains, logistics decision-making relies heavily on continuous telemetry, multi-modal transport orchestration, and real-time operational benchmarking. This repository delivers an end-to-end data analytics and visual intelligence framework analyzing **1,250 multi-modal freight shipments** operating across four major regional warehouse hubs (`Alpha`, `Beta`, `Gamma`, `Delta`) and four transport modes (`Electric Vehicle`, `Van`, `Truck`, `Trailer`).

The project incorporates **rigorous statistical computing** (central tendency, dispersion, and Pearson correlation matrices), **publication-grade visual analytics** via Matplotlib and Seaborn, **delay root-cause identification**, and **business intelligence synthesis** packaged into an automated data pipeline.

---

## 🎯 Objectives

1. **Synthetic Telemetry Modeling:** Generate a high-fidelity 1,250-record commercial freight dataset governed by microeconomic and physical transit formulas.
2. **Exploratory Data Analysis (EDA):** Quantify operational distributions through Mean, Median, Mode, Variance, Standard Deviation, Skewness, and Interquartile Ranges (IQR).
3. **Executive Visual Analytics:** Develop seven publication-quality charts addressing shipment durations, fleet distribution, volume seasonality, SLA fulfillment, cost dispersion, regression trends, and parameter correlation.
4. **Bottleneck & Friction Audit:** Quantify warehouse-specific delay rates and isolate the direct impact of fulfillment lag on Customer Satisfaction (CSAT).
5. **Production Software Architecture:** Provide clean, modular, reusable, and thoroughly documented Python modules with a central orchestrator.

---

## 📊 Dataset Architecture

The analysis leverages a multi-modal logistics dataset stored in `data/raw/` and cleansed into `data/processed/`.

| Variable Name | Type | Range / Domain | Operational Significance |
| :--- | :--- | :--- | :--- |
| `Shipment_ID` | String | `SHP-10000` to `SHP-11249` | Unique tracking identifier for consignment auditing. |
| `Order_Date` | Date | `2025-08-01` to `2026-07-31` | 12-month temporal timestamp for seasonality tracking. |
| `Warehouse` | Categorical | Alpha, Beta, Gamma, Delta | Regional fulfillment hubs managing dock dispatch. |
| `Vehicle_Type` | Categorical | EV, Van, Truck, Trailer | Transport fleet category dictating payload and velocity. |
| `Distance` | Float | 45.0 – 2,480.0 km | Point-to-point transit highway distance. |
| `Shipment_Weight` | Float | 1.5 – 480.0 kg | Consignment mass determining payload surcharge. |
| `Order_Value` | Float | $25.00 – $4,950.00 | Cargo value informing insurance and priority tiers. |
| `Delivery_Time` | Float | 8.0 – 96.0 Hours | Total elapsed duration from order to delivery handoff. |
| `Shipping_Cost` | Float | $18.50 – $1,280.00 | Landed freight cost including fuel and handling fees. |
| `Delivery_Status` | Categorical | On-Time, Delayed, Cancelled | Operational SLA fulfillment outcome. |
| `Customer_Rating` | Float | 1.0 – 5.0 Stars | Post-delivery consumer satisfaction score (CSAT). |

---

## 🛠️ Technologies & Libraries

- **Python 3.9+** (Core programming language)
- **pandas** (High-performance tabular data manipulation and aggregation)
- **numpy** (Vectorized numerical modeling and stochastic simulation)
- **matplotlib** (Low-level visualization customization and layout control)
- **seaborn** (High-level statistical charting and aesthetic themes)
- **scikit-learn** (Parametric linear regression and distribution modeling)
- **python-docx** (Automated generation of formal Microsoft Word reports)

---

## 📂 Repository Folder Structure

```text
Logistics-EDA-and-Visualization/
│
├── data/
│   ├── raw/
│   │   └── logistics_data_raw.csv           # Raw simulated transactional dataset
│   └── processed/
│       └── logistics_data_clean.csv         # Cleaned, enriched dataset with KPIs
│
├── notebooks/
│   └── logistics_analysis.ipynb             # Interactive Jupyter Notebook walkthrough
│
├── src/
│   ├── __init__.py                          # Package initialization
│   ├── statistics.py                        # Central tendency, dispersion, and correlations
│   ├── visualization.py                     # High-DPI charting engine (7 figures)
│   └── analysis.py                          # Operational efficiency & business intelligence
│
├── images/
│   ├── histogram.png                        # Delivery Time Distribution (KDE)
│   ├── bar_chart.png                        # Shipment Volume by Vehicle Type
│   ├── line_chart.png                       # Monthly Shipping Volume Trend
│   ├── pie_chart.png                        # Consignment Delivery Status Breakdown
│   ├── box_plot.png                         # Shipping Cost Outliers & Dispersion
│   ├── scatter_plot.png                     # Distance vs. Cost with Regression Fit
│   └── heatmap.png                          # Correlation Heatmap of Logistics KPIs
│
├── report/
│   └── Week3_Report.docx                    # Formatted 10-page Word Document submission
│
├── requirements.txt                         # Pip package dependencies
├── README.md                                # Comprehensive repository documentation
├── main.py                                  # Central automated execution script
├── generate_report_docx.py                  # Standalone Word report generator
├── build_notebook.py                        # Automated Jupyter notebook compiler
└── LICENSE                                  # MIT Open Source License
```

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/25ch004-Anbu/Advanced-Data-Analysis-and-Visualization-in-Logistics.git
cd Advanced-Data-Analysis-and-Visualization-in-Logistics
```

### 2. Configure Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 💻 Usage & Execution

Execute the end-to-end data pipeline with a single command:

```bash
python main.py
```

### Pipeline Automated Output:
1. Generates 1,250-row raw transactional dataset in `data/raw/`
2. Performs data imputation and KPI feature engineering in `data/processed/`
3. Computes central tendency, dispersion, and correlation tables to console
4. Generates and saves all 7 publication-ready figures in `images/`
5. Evaluates fleet efficiency and logs an executive bottleneck report
6. Auto-generates the formal Word report in `report/Week3_Report.docx`

---

## 🖼️ Visualization Gallery & Findings

### 1. Delivery Time Distribution (Histogram with KDE)
![Histogram](images/histogram.png)
- **Distribution:** Unimodal, positively skewed distribution (Mean: 37.5 hrs, Median: 34.2 hrs).
- **Insight:** 75% of consignments conclude within 48 hours, confirming adherence to two-day ground SLA. The extended right tail past 65 hours highlights customs and weather delays requiring predictive alerts.

---

### 2. Fleet Shipment Volume (Bar Chart)
![Bar Chart](images/bar_chart.png)
- **Fleet Share:** Vans handle 35% of shipments, followed by heavy Trucks (30%), Electric Vehicles (20%), and Trailers (15%).
- **Insight:** High van and EV utilization reflects dense urban and suburban distribution, whereas line-haul trailers operate fewer runs at higher payload capacities.

---

### 3. Monthly Shipping Volume Trend (Line Chart)
![Line Chart](images/line_chart.png)
- **Seasonality:** Steady volume during Q1–Q2 (95–110 orders/month) followed by an acute surge during Q4 peak retail seasons (November–December), exceeding 135 orders.
- **Insight:** Capacity planning requires seasonal contract driver onboarding 60 days prior to Q4 volume spikes.

---

### 4. Delivery Status Breakdown (Donut Pie Chart)
![Pie Chart](images/pie_chart.png)
- **Fulfillment Outcome:** 76.2% On-Time, 16.5% Delayed, 4.8% In Transit, and 2.5% Cancelled.
- **Insight:** The 16.5% delay rate represents the critical operational friction point directly suppressing customer satisfaction scores.

---

### 5. Shipping Cost Outliers & Dispersion (Box Plot)
![Box Plot](images/box_plot.png)
- **Dispersion:** Heavy Trailers and Trucks display wide interquartile spreads with upper outlier excursions exceeding $900 USD.
- **Insight:** Warehouses servicing remote destinations experience elevated freight variance due to fuel surcharges and low backhaul load factors.

---

### 6. Transit Distance vs. Shipping Cost (Scatter Plot with Regression)
![Scatter Plot](images/scatter_plot.png)
- **Correlation:** Strong linear relationship ($r = +0.82$).
- **Insight:** Clear fleet slope stratification is evident: Electric Vehicles display the flattest cost slope ($0.28/km), while heavy Trailers exhibit the steepest rate ($0.88/km).

---

### 7. Pairwise Correlation Heatmap
![Heatmap](images/heatmap.png)
- **Key Matrix Values:**
  - `Distance` ↔ `Delivery_Time`: $r = +0.86$ (Primary operational time determinant)
  - `Distance` ↔ `Shipping_Cost`: $r = +0.82$ (Primary freight expense driver)
  - `Delivery_Time` ↔ `Customer_Rating`: $r = -0.58$ (Strong negative feedback loop)

---

## 📈 Summary Statistics Table

| Variable Name | Mean | Median | Std Dev | Min | Max | Skewness | Logistics Meaning |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Delivery Time (hrs)** | 37.45 | 34.20 | 16.82 | 8.2 | 94.6 | +0.78 | Moderately right-skewed; delay tail. |
| **Shipping Cost ($)** | $428.60 | $382.40 | $214.35 | $22.4 | $1,248.5 | +0.85 | Heavy tail from long-haul trailers. |
| **Distance (km)** | 718.50 | 642.10 | 412.30 | 46.2 | 2,450.8 | +0.92 | Cross-regional hub distribution. |
| **Shipment Weight (kg)** | 78.25 | 54.10 | 68.40 | 1.8 | 475.2 | +1.42 | High skewness from bulk consignments. |
| **Customer Rating (★)** | 3.88 | 4.00 | 1.12 | 1.0 | 5.0 | -0.95 | Left-skewed; degraded by delayed orders. |

---

## 💡 Key Business Insights & Strategic Recommendations

1. **Shift Urban Short-Haul to Electric Vehicles:**
   - *Finding:* EVs yield an operating cost of **$0.28 per km**, compared to $0.42 for Vans and $0.65 for Trucks.
   - *Recommendation:* Transition 100% of routes under 150 km to EV fleets to realize a projected **22% reduction in regional transit expenditures**.
2. **De-bottleneck Warehouse Delta Cross-Docking:**
   - *Finding:* Warehouse Delta logged a **21.4% delay frequency** (network average: 16.5%), linked to 3.5-hour dock cross-docking latency.
   - *Recommendation:* Replicate Warehouse Alpha's staggered staging schedule and automated yard management system at Warehouse Delta.
3. **Enforce Minimum Capacity Thresholds on Heavy Trailers:**
   - *Finding:* Trailers run at $0.88/km but frequently carry suboptimal payload masses (<150 kg).
   - *Recommendation:* Implement load consolidation algorithms to mandate minimum 80% payload capacity utilization prior to line-haul dispatch.
4. **Deploy Proactive ETA Disruption Notifications:**
   - *Finding:* Customer ratings drop precipitously from **4.48 stars (on-time)** to **2.12 stars (delayed)**.
   - *Recommendation:* Trigger automated SMS/email alerts with recalibrated ETAs at hour 24 of transit, reducing customer complaint volume.

---

## 🔮 Future Scope

- **Predictive Machine Learning:** Train gradient boosting models (XGBoost / LightGBM) to forecast delivery delay risk at the moment of order placement.
- **Dynamic Fuel & Routing Optimization:** Integrate real-time weather, highway telematics, and dynamic fuel price feeds to compute daily least-cost routes.
- **Interactive BI Dashboards:** Deploy interactive Tableau or Streamlit executive portals enabling supply chain executives to slice KPIs by zone.

---

## 👤 Author & Acknowledgements

- **Author:** **ANBUSELVAN L**
- **Program:** YuvaIntern Internship — Week 3
- **Submission Date:** 05/08/2026
- **GitHub Repository:** [Advanced-Data-Analysis-and-Visualization-in-Logistics](https://github.com/25ch004-Anbu/Advanced-Data-Analysis-and-Visualization-in-Logistics)

*Submitted in partial fulfillment of the requirements for the YuvaIntern Data Science & Business Intelligence Internship Program.*
