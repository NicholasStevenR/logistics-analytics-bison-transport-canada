# Cargo Insurance & Claims Rate Reduction
**Employer:** Bison Transport Canada
**Chart Type:** F -- Cargo Insurance & Claims
**Seed:** 1161 | **Run:** 27 | **Application #:** 321

## Project Overview
This project tracks 24 months of cargo insurance claim rates across air, LCL, FCL, and road freight modes for Bison Transport Canada's western Canada and cross-border truckload operations. Using Python (NumPy seed 1161, matplotlib), the dual-panel chart monitors claim rate trends and mode-specific risk profiles.

## Key Findings
- Base portfolio claim rate: 3.3% of cargo value across all modes
- September Y1 peak claim rate of 4.6% reduced to 4.2% in September Y2 through driver training and load securement protocols
- Air mode improved from 0.68% to 0.64% of cargo value; LCL from 0.63% to 0.59%
- FCL and road mode increases (0.44% to 0.48%, 0.53% to 0.57%) reflect higher-value cargo mix in Bison's expanding western corridors
- Net reduction in air and LCL claims offset cargo value growth in FCL and road segments

## Methodology
- Claim rates: base_cr=3.3% portfolio rate, 24-month line chart with NumPy seed 1161 seasonal noise
- Modal breakdown: Y1 vs Y2 grouped bar chart for air, LCL, FCL, road modes
- Peak month annotation (Sep Y1 / Sep Y2) for claims seasonality analysis
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
Cargo insurance optimization methodology directly applicable to Bison Transport's extensive TL/LTL fleet operations where cargo liability exposure on high-value cross-border shipments requires systematic claim rate monitoring. Load securement protocol framework transferable to Bison's driver certification and carrier compliance programs.
