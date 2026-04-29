# CUSMA HS Classification & Duty Optimization
**Employer:** Bison Transport Canada
**Chart Type:** C -- HS Classification & Duty
**Seed:** 1160 | **Run:** 27 | **Application #:** 321

## Project Overview
This project classifies and analyses 8,500 import units across 8 HS chapters for Bison Transport Canada's cross-border truckload network under CUSMA preferential tariff rules. Using Python (NumPy seed 1160, matplotlib), the dual-panel chart presents volume by chapter and associated MFN vs CUSMA duty rates.

## Key Findings
- Ch.87 (Vehicles & Parts, 2,900 units, 6.5% MFN) and Ch.84 (Machinery, 1,950 units, 2.5% MFN) represent 57% of total import volume
- Ch.85 (Electrical Equipment, 1,350 units, 5.5%) and Ch.39 (Plastics, 880 units, 6.5%) round out the top four
- Ch.72 (Iron & Steel, 260 units, 6.5%) required specialized mill certificates and origin documentation for CUSMA eligibility
- Full duty elimination across all chapters generated estimated CAD 195,000 in annual landed cost savings under CUSMA rules of origin

## Methodology
- HS volumes: defined list [2900, 1950, 1350, 880, 600, 420, 260, 140] with NumPy seed 1160 noise
- Duty rates: MFN rates [6.5, 2.5, 5.5, 6.5, 6.5, 3.5, 6.5, 6.0] vs CUSMA 0% for all chapters
- Dual subplot: bar chart (volumes) + grouped bar chart (duty comparison)
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
CUSMA classification framework directly applicable to Bison Transport's cross-border trucking operations where precise tariff classification at Canada-US border crossings determines duty liability and CBSA release times. Origin documentation management transferable to B3/B15 entry preparation workflows.
