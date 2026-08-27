"""
=============================================================================
Logistics Data Analysis and Visualization
Module: visualization.py
Author: ANBUSELVAN L
Internship: YuvaIntern - Week 3
Date: 05/08/2026
=============================================================================
This module generates publication-quality data visualizations:
1. Histogram: Delivery Time Distribution (with KDE and statistics)
2. Bar Chart: Shipment Volume & Average Cost by Vehicle Type
3. Line Chart: Monthly Shipping Volume Trend & Delivery Velocity
4. Pie Chart: Delivery Status Breakdown (Donut style with percentage callouts)
5. Box Plot: Shipping Cost Outliers across Warehouses & Vehicles
6. Scatter Plot: Distance vs. Shipping Cost (with Regression Trendline)
7. Correlation Heatmap: Inter-variable Pearson correlation matrix
=============================================================================
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Executive aesthetics configuration
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Helvetica", "Arial"],
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.labelsize": 12,
    "axes.labelweight": "semibold",
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "figure.titlesize": 16,
    "figure.titleweight": "bold",
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight"
})

BRAND_PRIMARY = "#1E3A8A"    # Deep Navy
BRAND_SECONDARY = "#0D9488"  # Teal Cyan
BRAND_ACCENT = "#F59E0B"     # Amber / Gold
BRAND_DANGER = "#EF4444"     # Crimson Red
BRAND_MUTED = "#64748B"      # Slate Gray
BRAND_BG = "#F8FAFC"         # Clean Light Slate

def plot_delivery_time_histogram(df, output_path="images/histogram.png"):
    """
    1. Histogram: Delivery Time Distribution with KDE and central tendencies.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    
    mean_val = df["Delivery_Time"].mean()
    median_val = df["Delivery_Time"].median()
    
    sns.histplot(
        df["Delivery_Time"],
        kde=True,
        color=BRAND_PRIMARY,
        bins=35,
        line_kws={"linewidth": 2.5, "color": BRAND_SECONDARY},
        ax=ax,
        alpha=0.65
    )
    
    ax.axvline(mean_val, color=BRAND_DANGER, linestyle="--", linewidth=2, label=f"Mean: {mean_val:.1f} hrs")
    ax.axvline(median_val, color=BRAND_ACCENT, linestyle="-.", linewidth=2, label=f"Median: {median_val:.1f} hrs")
    
    ax.set_title("Delivery Time Distribution (Hours)", pad=15)
    ax.set_xlabel("Delivery Duration (Hours)")
    ax.set_ylabel("Shipment Frequency")
    ax.legend(frameon=True, facecolor="white", edgecolor="none", shadow=True)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_vehicle_volume_bar_chart(df, output_path="images/bar_chart.png"):
    """
    2. Bar Chart: Shipment Volume & Average Cost by Vehicle Type.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax1 = plt.subplots(figsize=(10, 6))
    
    vehicle_summary = df.groupby("Vehicle_Type").agg(
        Volume=("Shipment_ID", "count"),
        Avg_Cost=("Shipping_Cost", "mean")
    ).reset_index().sort_values(by="Volume", ascending=False)
    
    palette = [BRAND_PRIMARY, BRAND_SECONDARY, "#3B82F6", BRAND_ACCENT]
    bars = ax1.bar(
        vehicle_summary["Vehicle_Type"],
        vehicle_summary["Volume"],
        color=palette[:len(vehicle_summary)],
        width=0.55,
        edgecolor="#1E293B",
        linewidth=0.8,
        label="Shipment Volume"
    )
    
    for bar in bars:
        height = bar.get_height()
        ax1.annotate(
            f"{int(height)} orders",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center", va="bottom",
            fontsize=10, fontweight="bold", color="#1E293B"
        )
        
    ax1.set_title("Shipment Volume by Vehicle Fleet Category", pad=15)
    ax1.set_xlabel("Fleet Vehicle Type")
    ax1.set_ylabel("Total Number of Shipments", color="#1E293B")
    ax1.set_ylim(0, max(vehicle_summary["Volume"]) * 1.18)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_monthly_shipping_trend(df, output_path="images/line_chart.png"):
    """
    3. Line Chart: Monthly Shipping Trend (Volume & Average Cost).
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(11, 6))
    
    # Aggregate by Month
    monthly_data = df.copy()
    monthly_data["Month"] = pd.to_datetime(monthly_data["Order_Date"]).dt.to_period("M").astype(str)
    trend = monthly_data.groupby("Month").agg(
        Order_Count=("Shipment_ID", "count"),
        Avg_Delivery_Time=("Delivery_Time", "mean")
    ).reset_index().sort_values("Month")
    
    ax.plot(
        trend["Month"],
        trend["Order_Count"],
        marker="o",
        markersize=7,
        linewidth=2.8,
        color=BRAND_PRIMARY,
        label="Monthly Shipment Volume"
    )
    
    # Highlight high and low points
    max_idx = trend["Order_Count"].idxmax()
    min_idx = trend["Order_Count"].idxmin()
    
    ax.annotate(
        f"Peak: {trend.loc[max_idx, 'Order_Count']}",
        xy=(max_idx, trend.loc[max_idx, "Order_Count"]),
        xytext=(0, 10), textcoords="offset points",
        ha="center", fontweight="bold", color=BRAND_PRIMARY,
        arrowprops=dict(arrowstyle="->", color=BRAND_PRIMARY)
    )
    
    ax.set_title("Monthly Logistics Shipment Volume Trend (2025 - 2026)", pad=15)
    ax.set_xlabel("Order Month (YYYY-MM)")
    ax.set_ylabel("Number of Dispatched Shipments")
    plt.xticks(rotation=45)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper left", frameon=True)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_delivery_status_pie_chart(df, output_path="images/pie_chart.png"):
    """
    4. Pie Chart: Delivery Status Breakdown (Donut visualization).
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 8))
    
    status_counts = df["Delivery_Status"].value_counts()
    colors = {
        "Delivered On-Time": "#10B981",  # Emerald Green
        "Delayed": BRAND_ACCENT,         # Amber
        "In Transit": "#3B82F6",        # Blue
        "Cancelled": BRAND_DANGER       # Crimson Red
    }
    pie_colors = [colors.get(stat, BRAND_MUTED) for stat in status_counts.index]
    explode = [0.03 if s == "Delayed" else (0.05 if s == "Cancelled" else 0.0) for s in status_counts.index]
    
    wedges, texts, autotexts = ax.pie(
        status_counts,
        labels=status_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=pie_colors,
        explode=explode,
        pctdistance=0.75,
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2)
    )
    
    for t in texts:
        t.set_fontsize(11)
        t.set_fontweight("semibold")
    for at in autotexts:
        at.set_fontsize(10)
        at.set_fontweight("bold")
        at.set_color("white")
        
    ax.set_title("Consignment Delivery Status Breakdown", pad=20)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_shipping_cost_box_plot(df, output_path="images/box_plot.png"):
    """
    5. Box Plot: Shipping Cost Outliers across Vehicle Types and Warehouses.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(11, 6))
    
    sns.boxplot(
        data=df,
        x="Vehicle_Type",
        y="Shipping_Cost",
        hue="Warehouse",
        palette="Blues",
        ax=ax,
        fliersize=4,
        linewidth=1.2
    )
    
    ax.set_title("Shipping Cost Distribution & Outliers by Fleet Type and Hub", pad=15)
    ax.set_xlabel("Vehicle Fleet Category")
    ax.set_ylabel("Shipping Cost ($ USD)")
    ax.legend(title="Hub Warehouse", bbox_to_anchor=(1.02, 1), loc="upper left", frameon=True)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_distance_vs_cost_scatter(df, output_path="images/scatter_plot.png"):
    """
    6. Scatter Plot: Transit Distance vs. Shipping Cost with Regression Line.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    
    palette = {
        "Electric Vehicle": "#10B981",
        "Van": "#3B82F6",
        "Truck": BRAND_PRIMARY,
        "Trailer": BRAND_ACCENT
    }
    
    sns.scatterplot(
        data=df,
        x="Distance",
        y="Shipping_Cost",
        hue="Vehicle_Type",
        palette=palette,
        alpha=0.75,
        s=45,
        ax=ax,
        edgecolor="none"
    )
    
    # Overall linear regression fit
    sns.regplot(
        data=df,
        x="Distance",
        y="Shipping_Cost",
        scatter=False,
        ax=ax,
        color=BRAND_DANGER,
        line_kws={"linewidth": 2.2, "label": "Global Linear Fit"}
    )
    
    ax.set_title("Transit Distance vs. Shipping Cost Correlation", pad=15)
    ax.set_xlabel("Transit Distance (Kilometers)")
    ax.set_ylabel("Freight Shipping Cost ($ USD)")
    ax.legend(title="Fleet Vehicle", frameon=True, facecolor="white", shadow=True)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def plot_correlation_heatmap(df, output_path="images/heatmap.png"):
    """
    7. Correlation Heatmap of Logistics Numerical Parameters.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 7))
    
    numeric_cols = ["Distance", "Shipment_Weight", "Order_Value", "Delivery_Time", "Shipping_Cost", "Customer_Rating"]
    corr_matrix = df[numeric_cols].corr()
    
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    
    sns.heatmap(
        corr_matrix,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        vmin=-1,
        vmax=1,
        linewidths=1.2,
        linecolor="white",
        cbar_kws={"shrink": 0.8, "label": "Pearson Correlation (r)"},
        ax=ax,
        square=True
    )
    
    ax.set_title("Pairwise Correlation Matrix of Logistics Variables", pad=15)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"[CHART] Generated: {output_path}")

def generate_all_visualizations(df, output_dir="images"):
    """
    Convenience orchestrator to build and export all 7 required figures.
    """
    os.makedirs(output_dir, exist_ok=True)
    print("\n--- GENERATING PUBLICATION-GRADE VISUALIZATIONS ---")
    plot_delivery_time_histogram(df, os.path.join(output_dir, "histogram.png"))
    plot_vehicle_volume_bar_chart(df, os.path.join(output_dir, "bar_chart.png"))
    plot_monthly_shipping_trend(df, os.path.join(output_dir, "line_chart.png"))
    plot_delivery_status_pie_chart(df, os.path.join(output_dir, "pie_chart.png"))
    plot_shipping_cost_box_plot(df, os.path.join(output_dir, "box_plot.png"))
    plot_distance_vs_cost_scatter(df, os.path.join(output_dir, "scatter_plot.png"))
    plot_correlation_heatmap(df, os.path.join(output_dir, "heatmap.png"))
    print("[SUCCESS] All 7 charts successfully rendered and saved to images/\n")
