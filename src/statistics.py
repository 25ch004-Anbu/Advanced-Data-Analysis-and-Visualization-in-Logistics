"""
=============================================================================
Logistics Data Analysis and Visualization
Module: statistics.py
Author: ANBUSELVAN L
Internship: YuvaIntern - Week 3
Date: 05/08/2026
=============================================================================
This module provides statistical computing functions for logistics operations:
- Synthetic realistic data generation
- Central tendency metrics (Mean, Median, Mode)
- Dispersion metrics (Variance, Standard Deviation, IQR, Range)
- Parametric & non-parametric correlation analysis
- Warehouse and vehicle fleet aggregations
=============================================================================
"""

import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_logistics_data(num_records=1250, random_seed=42, output_raw_path=None):
    """
    Simulates a highly realistic logistics operational dataset.
    
    Parameters:
        num_records (int): Number of shipment transactions to generate.
        random_seed (int): Reproducibility seed.
        output_raw_path (str, optional): Filepath to save raw CSV.
        
    Returns:
        pd.DataFrame: Simulated raw logistics dataset.
    """
    np.random.seed(random_seed)
    
    # 1. Shipment Identifiers
    shipment_ids = [f"SHP-{10000 + i}" for i in range(num_records)]
    
    # 2. Warehouses (Distribution Hubs)
    warehouses = ["Warehouse Alpha", "Warehouse Beta", "Warehouse Gamma", "Warehouse Delta"]
    warehouse_weights = [0.35, 0.28, 0.22, 0.15]
    assigned_warehouses = np.random.choice(warehouses, size=num_records, p=warehouse_weights)
    
    # 3. Vehicle Fleet Types
    vehicle_types = ["Electric Vehicle", "Van", "Truck", "Trailer"]
    vehicle_weights = [0.20, 0.35, 0.30, 0.15]
    assigned_vehicles = np.random.choice(vehicle_types, size=num_records, p=vehicle_weights)
    
    # 4. Dates spanning past 12 months
    start_date = datetime(2025, 8, 1)
    date_offsets = np.random.randint(0, 365, size=num_records)
    order_dates = [start_date + timedelta(days=int(offset)) for offset in date_offsets]
    
    # 5. Operational Variables
    # Distance in Kilometers (50 km - 2,500 km)
    distances = np.random.gamma(shape=4.0, scale=180.0, size=num_records)
    distances = np.clip(distances, 45.0, 2480.0).round(1)
    
    # Shipment Weight in Kilograms (1 kg - 500 kg)
    weights = np.random.exponential(scale=75.0, size=num_records) + 2.0
    weights = np.clip(weights, 1.5, 480.0).round(2)
    
    # Order Value in USD ($20 - $5,000)
    order_values = np.random.lognormal(mean=5.5, sigma=0.9, size=num_records)
    order_values = np.clip(order_values, 25.0, 4950.0).round(2)
    
    # Cost & Time modeling based on physics and economics
    costs = []
    delivery_times = []
    statuses = []
    ratings = []
    
    vehicle_cost_per_km = {
        "Electric Vehicle": 0.28,
        "Van": 0.42,
        "Truck": 0.65,
        "Trailer": 0.88
    }
    
    vehicle_base_speed_kmh = {
        "Electric Vehicle": 45.0,
        "Van": 60.0,
        "Truck": 52.0,
        "Trailer": 42.0
    }
    
    for i in range(num_records):
        dist = distances[i]
        wt = weights[i]
        veh = assigned_vehicles[i]
        val = order_values[i]
        
        # Shipping Cost model: Fixed Base + Distance Cost + Weight Surcharge + Handling
        base_fee = 25.0
        km_rate = vehicle_cost_per_km[veh]
        weight_surcharge = wt * 0.38
        value_insurance = val * 0.008
        noise_cost = np.random.normal(0, 12.0)
        
        total_cost = base_fee + (dist * km_rate) + weight_surcharge + value_insurance + noise_cost
        total_cost = max(18.5, round(total_cost, 2))
        costs.append(total_cost)
        
        # Delivery Time model: Transit hours + Fulfillment dispatch + Traffic/Customs Delay
        speed = vehicle_base_speed_kmh[veh]
        transit_hours = dist / speed
        dispatch_hours = np.random.uniform(4.0, 14.0)
        random_delay = np.random.exponential(scale=6.0) if np.random.rand() < 0.25 else np.random.uniform(0.5, 4.0)
        
        total_time = transit_hours + dispatch_hours + random_delay
        total_time = max(8.0, round(total_time, 1))
        delivery_times.append(total_time)
        
        # Delivery Status
        # Benchmark expected SLA is transit_hours + 12
        sla_threshold = transit_hours + 14.0
        cancellation_chance = 0.025
        in_transit_chance = 0.05
        
        roll = np.random.rand()
        if roll < cancellation_chance:
            status = "Cancelled"
            rating = 1.0
        elif roll < cancellation_chance + in_transit_chance:
            status = "In Transit"
            rating = np.nan  # Not yet rated
        else:
            if total_time > (sla_threshold * 1.25):
                status = "Delayed"
                rating = float(np.random.choice([1, 2, 3], p=[0.35, 0.45, 0.20]))
            else:
                status = "Delivered On-Time"
                rating = float(np.random.choice([3, 4, 5], p=[0.08, 0.32, 0.60]))
                
        statuses.append(status)
        ratings.append(rating)
        
    df = pd.DataFrame({
        "Shipment_ID": shipment_ids,
        "Order_Date": [d.strftime("%Y-%m-%d") for d in order_dates],
        "Warehouse": assigned_warehouses,
        "Vehicle_Type": assigned_vehicles,
        "Distance": distances,
        "Shipment_Weight": weights,
        "Order_Value": order_values,
        "Delivery_Time": delivery_times,
        "Shipping_Cost": costs,
        "Delivery_Status": statuses,
        "Customer_Rating": ratings
    })
    
    # Introduce small realistic missingness for raw simulation demonstration
    raw_df = df.copy()
    missing_indices = np.random.choice(num_records, size=15, replace=False)
    raw_df.loc[missing_indices, "Customer_Rating"] = np.nan
    
    if output_raw_path:
        os.makedirs(os.path.dirname(output_raw_path), exist_ok=True)
        raw_df.to_csv(output_raw_path, index=False)
        print(f"[DATA] Raw logistics data exported to: {output_raw_path} ({len(raw_df)} records)")
        
    return raw_df

def clean_logistics_data(raw_df, output_clean_path=None):
    """
    Cleans raw dataset, imputes missing values, and adds feature engineering columns.
    
    Parameters:
        raw_df (pd.DataFrame): Raw input data.
        output_clean_path (str, optional): Target clean CSV path.
        
    Returns:
        pd.DataFrame: Cleaned and enriched dataset.
    """
    clean_df = raw_df.copy()
    clean_df["Order_Date"] = pd.to_datetime(clean_df["Order_Date"])
    
    # Impute missing Customer_Rating with median of delivery status
    clean_df["Customer_Rating"] = clean_df.groupby("Delivery_Status")["Customer_Rating"].transform(
        lambda s: s.fillna(s.median())
    )
    # If still NaN (e.g. In Transit), fill with overall median
    clean_df["Customer_Rating"] = clean_df["Customer_Rating"].fillna(clean_df["Customer_Rating"].median())
    
    # Feature Engineering
    clean_df["Cost_Per_KM"] = (clean_df["Shipping_Cost"] / clean_df["Distance"]).round(3)
    clean_df["Transit_Speed_KMH"] = (clean_df["Distance"] / clean_df["Delivery_Time"]).round(2)
    clean_df["Delay_Flag"] = (clean_df["Delivery_Status"] == "Delayed").astype(int)
    clean_df["Month_Year"] = clean_df["Order_Date"].dt.to_period("M").astype(str)
    
    if output_clean_path:
        os.makedirs(os.path.dirname(output_clean_path), exist_ok=True)
        clean_df.to_csv(output_clean_path, index=False)
        print(f"[DATA] Cleaned logistics data exported to: {output_clean_path} ({len(clean_df)} records)")
        
    return clean_df

def calculate_descriptive_statistics(df, numeric_cols=None):
    """
    Computes rigorous statistical summary including Central Tendency and Dispersion.
    
    Parameters:
        df (pd.DataFrame): Input dataframe.
        numeric_cols (list, optional): Numerical columns to analyze.
        
    Returns:
        pd.DataFrame: Comprehensive summary statistics table.
    """
    if numeric_cols is None:
        numeric_cols = ["Delivery_Time", "Shipping_Cost", "Distance", "Shipment_Weight", "Order_Value", "Customer_Rating"]
        
    stats_records = []
    
    for col in numeric_cols:
        series = df[col].dropna()
        mean_val = series.mean()
        median_val = series.median()
        mode_val = series.mode().iloc[0] if not series.mode().empty else np.nan
        std_val = series.std()
        var_val = series.var()
        min_val = series.min()
        max_val = series.max()
        range_val = max_val - min_val
        q25 = series.quantile(0.25)
        q75 = series.quantile(0.75)
        iqr_val = q75 - q25
        skew_val = series.skew()
        
        stats_records.append({
            "Variable": col,
            "Count": len(series),
            "Mean": round(mean_val, 2),
            "Median": round(median_val, 2),
            "Mode": round(mode_val, 2),
            "Std Dev": round(std_val, 2),
            "Variance": round(var_val, 2),
            "Min": round(min_val, 2),
            "Max": round(max_val, 2),
            "Range": round(range_val, 2),
            "IQR": round(iqr_val, 2),
            "Skewness": round(skew_val, 2)
        })
        
    return pd.DataFrame(stats_records)

def calculate_correlation_matrix(df, numeric_cols=None, method="pearson"):
    """
    Computes pairwise correlation matrix for numerical logistics metrics.
    
    Parameters:
        df (pd.DataFrame): Dataframe.
        numeric_cols (list): Selected numeric columns.
        method (str): 'pearson' or 'spearman'.
        
    Returns:
        pd.DataFrame: Correlation coefficients matrix.
    """
    if numeric_cols is None:
        numeric_cols = ["Distance", "Shipment_Weight", "Order_Value", "Delivery_Time", "Shipping_Cost", "Customer_Rating"]
    return df[numeric_cols].corr(method=method).round(3)

def calculate_warehouse_performance(df):
    """
    Aggregates operational metrics across regional fulfillment warehouses.
    """
    summary = df.groupby("Warehouse").agg(
        Total_Shipments=("Shipment_ID", "count"),
        Avg_Delivery_Time=("Delivery_Time", "mean"),
        Avg_Shipping_Cost=("Shipping_Cost", "mean"),
        Avg_Rating=("Customer_Rating", "mean"),
        Delay_Rate=("Delivery_Status", lambda s: round((s == "Delayed").mean() * 100, 2))
    ).reset_index()
    
    summary["Avg_Delivery_Time"] = summary["Avg_Delivery_Time"].round(2)
    summary["Avg_Shipping_Cost"] = summary["Avg_Shipping_Cost"].round(2)
    summary["Avg_Rating"] = summary["Avg_Rating"].round(2)
    return summary

def calculate_vehicle_performance(df):
    """
    Aggregates fleet efficiency by vehicle category.
    """
    summary = df.groupby("Vehicle_Type").agg(
        Total_Shipments=("Shipment_ID", "count"),
        Avg_Distance=("Distance", "mean"),
        Avg_Weight=("Shipment_Weight", "mean"),
        Avg_Cost=("Shipping_Cost", "mean"),
        Cost_Per_KM=("Cost_Per_KM", "mean") if "Cost_Per_KM" in df.columns else ("Shipping_Cost", lambda c: (c / df["Distance"]).mean())
    ).reset_index()
    
    summary["Avg_Distance"] = summary["Avg_Distance"].round(1)
    summary["Avg_Weight"] = summary["Avg_Weight"].round(2)
    summary["Avg_Cost"] = summary["Avg_Cost"].round(2)
    summary["Cost_Per_KM"] = summary["Cost_Per_KM"].round(3)
    return summary

if __name__ == "__main__":
    data_raw = generate_logistics_data(1200)
    data_clean = clean_logistics_data(data_raw)
    stats_df = calculate_descriptive_statistics(data_clean)
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(stats_df.to_string(index=False))
    
    corr_df = calculate_correlation_matrix(data_clean)
    print("\n--- CORRELATION MATRIX ---")
    print(corr_df.to_string())
