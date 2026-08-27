"""
Builds the Jupyter Notebook notebooks/logistics_analysis.ipynb
"""

import json
import os

def create_notebook():
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Advanced Data Analysis and Visualization in Logistics\n",
                    "### YuvaIntern Internship — Week 3 Submission\n",
                    "**Candidate:** ANBUSELVAN L  \n",
                    "**Submission Date:** 05/08/2026  \n",
                    "**Repository:** [Logistics-EDA-and-Visualization](https://github.com/25ch004-Anbu/Advanced-Data-Analysis-and-Visualization-in-Logistics)\n",
                    "\n",
                    "---\n",
                    "## 1. Project Overview & Objectives\n",
                    "This notebook implements an end-to-end Exploratory Data Analysis (EDA), statistical computing, and visualization workflow on multi-modal freight logistics telemetry.\n",
                    "\n",
                    "### Key Analytical Questions:\n",
                    "1. How does transit distance govern landed shipping cost and delivery duration across diverse fleet types?\n",
                    "2. Which regional warehouse hubs suffer the most acute cross-docking and dispatch bottlenecks?\n",
                    "3. How severely do delivery delays degrade customer satisfaction (CSAT) ratings?\n",
                    "4. What operational interventions can reduce freight expenditures while safeguarding SLA adherence?"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 1,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Import foundational data science and visualization libraries\n",
                    "import os\n",
                    "import sys\n",
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "\n",
                    "# Set executive visualization aesthetics\n",
                    "plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')\n",
                    "plt.rcParams['figure.dpi'] = 150\n",
                    "plt.rcParams['font.sans-serif'] = ['Segoe UI', 'DejaVu Sans', 'Arial']\n",
                    "\n",
                    "# Add root directory to sys.path\n",
                    "sys.path.append('..')\n",
                    "from src.statistics import (\n",
                    "    generate_logistics_data,\n",
                    "    clean_logistics_data,\n",
                    "    calculate_descriptive_statistics,\n",
                    "    calculate_correlation_matrix,\n",
                    "    calculate_warehouse_performance,\n",
                    "    calculate_vehicle_performance\n",
                    ")\n",
                    "from src.analysis import generate_executive_insights_report\n",
                    "\n",
                    "print('Environment and modules loaded successfully.')"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 2. Data Ingestion & Preprocessing\n",
                    "We simulate and inspect 1,250 realistic multi-modal logistics transactions spanning four regional warehouses (`Alpha`, `Beta`, `Gamma`, `Delta`) and four vehicle fleet categories (`Electric Vehicle`, `Van`, `Truck`, `Trailer`)."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 2,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Generate or load dataset\n",
                    "raw_path = '../data/raw/logistics_data_raw.csv'\n",
                    "clean_path = '../data/processed/logistics_data_clean.csv'\n",
                    "\n",
                    "if os.path.exists(raw_path):\n",
                    "    df_raw = pd.read_csv(raw_path)\n",
                    "else:\n",
                    "    df_raw = generate_logistics_data(1250, output_raw_path=raw_path)\n",
                    "\n",
                    "df_clean = clean_logistics_data(df_raw, output_clean_path=clean_path)\n",
                    "print(f'Dataset Dimensions: {df_clean.shape[0]} rows, {df_clean.shape[1]} columns')\n",
                    "df_clean.head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 3. Exploratory Data Analysis & Statistical Profiling\n",
                    "We calculate central tendency (Mean, Median, Mode) and measures of dispersion (Standard Deviation, Variance, Range, IQR, Skewness)."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 3,
                "metadata": {},
                "outputs": [],
                "source": [
                    "stats_table = calculate_descriptive_statistics(df_clean)\n",
                    "stats_table"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 4,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Correlation Matrix across continuous variables\n",
                    "corr_table = calculate_correlation_matrix(df_clean)\n",
                    "corr_table"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 4. Visual Analytics Suite\n",
                    "Below we render the 7 core project visualizations for logistics intelligence."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 5,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 1. Delivery Time Distribution (Histogram with KDE)\n",
                    "fig, ax = plt.subplots(figsize=(10, 5))\n",
                    "sns.histplot(df_clean['Delivery_Time'], kde=True, color='#1E3A8A', bins=35, ax=ax)\n",
                    "ax.axvline(df_clean['Delivery_Time'].mean(), color='#EF4444', linestyle='--', linewidth=2, label=f\"Mean: {df_clean['Delivery_Time'].mean():.1f}h\")\n",
                    "ax.axvline(df_clean['Delivery_Time'].median(), color='#F59E0B', linestyle='-.', linewidth=2, label=f\"Median: {df_clean['Delivery_Time'].median():.1f}h\")\n",
                    "ax.set_title('Delivery Time Distribution (Hours)', fontsize=14, fontweight='bold')\n",
                    "ax.set_xlabel('Delivery Time (Hours)')\n",
                    "ax.legend()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 6,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 2. Shipment Volume by Vehicle Type (Bar Chart)\n",
                    "fig, ax = plt.subplots(figsize=(9, 5))\n",
                    "veh_vol = df_clean['Vehicle_Type'].value_counts()\n",
                    "sns.barplot(x=veh_vol.index, y=veh_vol.values, palette=['#1E3A8A', '#0D9488', '#3B82F6', '#F59E0B'], ax=ax)\n",
                    "for p in ax.patches:\n",
                    "    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()), ha='center', va='bottom', fontsize=10, fontweight='bold')\n",
                    "ax.set_title('Shipment Volume by Vehicle Fleet Type', fontsize=14, fontweight='bold')\n",
                    "ax.set_ylabel('Shipment Count')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 7,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 3. Monthly Shipping Trend (Line Chart)\n",
                    "monthly_orders = df_clean.groupby('Month_Year')['Shipment_ID'].count().reset_index()\n",
                    "fig, ax = plt.subplots(figsize=(11, 5))\n",
                    "ax.plot(monthly_orders['Month_Year'], monthly_orders['Shipment_ID'], marker='o', color='#1E3A8A', linewidth=2.5)\n",
                    "ax.set_title('Monthly Shipment Volume Trend (2025 - 2026)', fontsize=14, fontweight='bold')\n",
                    "ax.set_xlabel('Month')\n",
                    "ax.set_ylabel('Dispatched Orders')\n",
                    "plt.xticks(rotation=45)\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 8,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 4. Delivery Status Breakdown (Donut Pie Chart)\n",
                    "fig, ax = plt.subplots(figsize=(7, 7))\n",
                    "status_counts = df_clean['Delivery_Status'].value_counts()\n",
                    "colors = ['#10B981', '#F59E0B', '#3B82F6', '#EF4444']\n",
                    "ax.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=140, colors=colors, wedgeprops=dict(width=0.45, edgecolor='w', linewidth=2))\n",
                    "ax.set_title('Consignment Delivery Status Breakdown', fontsize=14, fontweight='bold')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 9,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 5. Shipping Cost Outliers (Box Plot)\n",
                    "fig, ax = plt.subplots(figsize=(10, 5))\n",
                    "sns.boxplot(data=df_clean, x='Vehicle_Type', y='Shipping_Cost', hue='Warehouse', palette='Blues', ax=ax)\n",
                    "ax.set_title('Shipping Cost Outliers by Vehicle Type and Warehouse Hub', fontsize=14, fontweight='bold')\n",
                    "ax.set_ylabel('Shipping Cost ($ USD)')\n",
                    "plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 10,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 6. Distance vs. Cost (Scatter Plot with Regression)\n",
                    "fig, ax = plt.subplots(figsize=(10, 5))\n",
                    "sns.scatterplot(data=df_clean, x='Distance', y='Shipping_Cost', hue='Vehicle_Type', alpha=0.7, ax=ax)\n",
                    "sns.regplot(data=df_clean, x='Distance', y='Shipping_Cost', scatter=False, color='#EF4444', ax=ax)\n",
                    "ax.set_title('Distance vs. Shipping Cost by Fleet Vehicle', fontsize=14, fontweight='bold')\n",
                    "ax.set_xlabel('Transit Distance (km)')\n",
                    "ax.set_ylabel('Shipping Cost ($)')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 11,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# 7. Correlation Heatmap\n",
                    "fig, ax = plt.subplots(figsize=(8, 6))\n",
                    "sns.heatmap(corr_table, annot=True, fmt='.2f', cmap='Blues', vmin=-1, vmax=1, ax=ax, square=True)\n",
                    "ax.set_title('Pairwise Correlation Heatmap of Logistics KPIs', fontsize=14, fontweight='bold')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 5. Executive Analytical Insights & Recommendations"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 12,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(generate_executive_insights_report(df_clean))"
                ]
            }
        ],
        "metadata": {
            "language_info": {
                "name": "python",
                "version": "3.9.10"
            },
            "orig_nbformat": 4
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    out_dir = "notebooks"
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "logistics_analysis.ipynb")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"[NOTEBOOK] Created Jupyter Notebook: {out_file}")

if __name__ == "__main__":
    create_notebook()
