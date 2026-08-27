"""
=============================================================================
Project Title: Advanced Data Analysis and Visualization in Logistics
Program: YuvaIntern - Week 3 Submission
Author: ANBUSELVAN L
Submission Date: 05/08/2026
=============================================================================
Central Execution Script (main.py):
1. Simulates realistic raw logistics dataset (data/raw/)
2. Preprocesses and enriches cleaned dataset (data/processed/)
3. Computes summary statistics (Central Tendency, Dispersion, Correlations)
4. Generates all 7 required publication-grade visualizations (images/)
5. Extracts and logs deep business intelligence insights
6. Compiles the formal Microsoft Word Report (report/Week3_Report.docx)
=============================================================================
"""

import os
import sys
import pandas as pd

# Add root and src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.statistics import (
    generate_logistics_data,
    clean_logistics_data,
    calculate_descriptive_statistics,
    calculate_correlation_matrix,
    calculate_warehouse_performance,
    calculate_vehicle_performance
)
from src.visualization import generate_all_visualizations
from src.analysis import generate_executive_insights_report
from generate_report_docx import create_word_report

def main():
    print("=" * 78)
    print("   YUVAINTERN WEEK 3: ADVANCED DATA ANALYSIS & VISUALIZATION IN LOGISTICS   ")
    print("   Author: ANBUSELVAN L  |  Date: 05/08/2026")
    print("=" * 78)
    
    # Define primary filepaths
    raw_data_path = os.path.join("data", "raw", "logistics_data_raw.csv")
    clean_data_path = os.path.join("data", "processed", "logistics_data_clean.csv")
    images_dir = "images"
    report_docx_path = os.path.join("report", "Week3_Report.docx")
    
    # -------------------------------------------------------------------------
    # Step 1: Data Simulation & Generation
    # -------------------------------------------------------------------------
    print("\n[STEP 1/6] Generating realistic logistics transactional dataset...")
    df_raw = generate_logistics_data(
        num_records=1250,
        random_seed=42,
        output_raw_path=raw_data_path
    )
    print(f" -> Raw dataset shape: {df_raw.shape} (1,250 shipments, 11 features)")
    
    # -------------------------------------------------------------------------
    # Step 2: Data Preprocessing & Cleaning
    # -------------------------------------------------------------------------
    print("\n[STEP 2/6] Cleaning data and engineering logistics KPIs...")
    df_clean = clean_logistics_data(
        raw_df=df_raw,
        output_clean_path=clean_data_path
    )
    print(f" -> Cleaned dataset shape: {df_clean.shape} (Includes Cost_Per_KM, Delay_Flag)")
    
    # -------------------------------------------------------------------------
    # Step 3: Statistical Profiling
    # -------------------------------------------------------------------------
    print("\n[STEP 3/6] Computing descriptive statistics and correlation matrices...")
    stats_summary = calculate_descriptive_statistics(df_clean)
    print("\n--- SUMMARY STATISTICS TABLE ---")
    print(stats_summary.to_string(index=False))
    
    corr_matrix = calculate_correlation_matrix(df_clean)
    print("\n--- PEARSON CORRELATION MATRIX ---")
    print(corr_matrix.to_string())
    
    print("\n--- WAREHOUSE PERFORMANCE BENCHMARK ---")
    wh_bench = calculate_warehouse_performance(df_clean)
    print(wh_bench.to_string(index=False))
    
    print("\n--- FLEET VEHICLE EFFICIENCY BENCHMARK ---")
    veh_bench = calculate_vehicle_performance(df_clean)
    print(veh_bench.to_string(index=False))
    
    # -------------------------------------------------------------------------
    # Step 4: High-Resolution Data Visualizations
    # -------------------------------------------------------------------------
    print("\n[STEP 4/6] Rendering and exporting 7 publication-grade visualizations...")
    generate_all_visualizations(df_clean, output_dir=images_dir)
    
    # -------------------------------------------------------------------------
    # Step 5: Business Intelligence & Executive Insights
    # -------------------------------------------------------------------------
    print("\n[STEP 5/6] Synthesizing Business Intelligence & Operational Insights...")
    exec_report = generate_executive_insights_report(df_clean)
    print(exec_report)
    
    # -------------------------------------------------------------------------
    # Step 6: Formal Microsoft Word Report Generation
    # -------------------------------------------------------------------------
    print("\n[STEP 6/6] Compiling formal Microsoft Word Report (.docx)...")
    create_word_report(output_docx_path=report_docx_path, images_dir=images_dir)
    
    print("\n" + "=" * 78)
    print("   [PIPELINE COMPLETE] All deliverables generated successfully!")
    print(f"   * Raw Data:         {raw_data_path}")
    print(f"   * Cleaned Data:     {clean_data_path}")
    print(f"   * Charts Directory: {images_dir}/ (7 PNG images)")
    print(f"   * Word Report:      {report_docx_path}")
    print("=" * 78 + "\n")

if __name__ == "__main__":
    main()
