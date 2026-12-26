# Forestry Carbon Sinks under Subnational Emissions Trading: Spatial Potential, Partial-Equilibrium Crowding-Out, and Institutional Evidence from Guangdong

An interdisciplinary environmental economics project combining **spatial land-use forecasting (PLUS–InVEST)**, **partial-equilibrium carbon market modeling**, and **first-hand institutional fieldwork** across Guangdong Province, China (one of China's earliest subnational Emissions Trading System pilots).

---

## 1. Research Motivation
Nature-based Solutions (NbS), particularly forestry carbon sinks, offer cost-effective abatement pathways under carbon neutrality targets. However, deploying forestry offsets within regional carbon markets faces two core economic tensions:
1. **The Cost–Innovation Trade-Off**: Uncapped low-cost forestry offsets and fiscal subsidies (Payments for Ecosystem Services, PES) lower compliance costs, yet depress equilibrium permit prices and risk **crowding out direct industrial decarbonization**.
2. **Spatial Resource–Capability Mismatch**: Regions rich in ecological carbon stocks often lack fiscal budgets and technical MRV (Monitoring, Reporting, and Verification) capacity, whereas industrialized urban cores hold capital and abatement demand but little forest land.

---

## 2. Analytical Framework & Key Findings

### Pillar A: Spatial Land-Use & Carbon Stock Dynamics (2005–2030)
Coupling the **PLUS** (Patch-generating Land Use Simulation, Cellular Automata + Random Forest) and **InVEST** Carbon Storage models across 21 prefecture-level cities in Guangdong:
- **Spatial Polarization**: Carbon density follows a stark *"North-High, South-Low"* gradient—concentrated in the Northern Ecological Development Zone (Shaoguan, Heyuan, Meizhou) while depleted across the urbanized Pearl River Delta (PRD).
- **Urbanization Squeeze**: Simulated land-use transitions (2005–2030) project continued forestland conversion into construction land, yielding an estimated cumulative terrestrial carbon stock decline of ~16.7 Mt C *(verify exact unit from raw raster)* and slowing reductions in regional carbon emission intensity after 2023.
- **Regional Sink Divergence**: Western Guangdong and Jiangmen emerge as net incremental carbon sinks driven by mangrove restoration and coastal shelterbelt programs.

---

### Pillar B: Partial-Equilibrium Carbon Market Model (Offsets vs. Fiscal PES)
Extending Lin & Ge (2019), we formulate a closed regional carbon market ($i = 1, \dots, n$) where each region minimizes compliance costs across direct industrial abatement ($R_i$), forestry carbon sinks ($F_i$), and permit trading ($Q_i$), subject to mandatory abatement $A_i$ and market clearing $\sum_{i=1}^n Q_i = 0$:

$$\min_{R_i, F_i, Q_i} \; a_i R_i^2 Y_i + b_i F_i^2 Y_i - s F_i + P Q_i \quad \text{s.t.} \quad R_i + F_i + Q_i \ge A_i$$

where $Y_i$ denotes regional economic scale (GDP), $P$ is the equilibrium permit price, and $s \ge 0$ is an external fiscal PES subsidy per unit of forestry carbon sink. First-order Lagrangian conditions yield:

$$R_i^* = \frac{P}{2 a_i Y_i}, \qquad F_i^* = \frac{P + s}{2 b_i Y_i}$$

Comparing four policy regimes (reproducible via `src/carbon_market_equilibrium.py`):
1. **Price Depression**: Introducing uncapped offsets ($S2$) and fiscal PES ($S3$) strictly lowers equilibrium carbon prices: $P_1 > P_2 > P_3$.
2. **Direct Abatement Crowding-Out**: Because $\frac{\partial R_i^*}{\partial P} > 0$ and $\frac{\partial P}{\partial s} < 0$, uncapped offsets and subsidies strictly reduce direct industrial abatement ($R_{i,3}^* < R_{i,2}^* < R_{i,1}^*$).
3. **Policy Implication (Dual-Track Calibration)**: While $P$ and $s$ act as additive financial substitutes in the static supply function $F_i^*$, institutionally fiscal PES provides an upfront risk-hedging floor against carbon price volatility and long forestry cycles—**provided that market offsets are subject to an explicit compliance cap (e.g., 10% in Guangdong ETS)** to preserve industrial decarbonization incentives.

---

### Pillar C: Subnational Transaction Ledger & Institutional Fieldwork
We compiled **15 documented forestry and blue-carbon transactions** in Guangdong (2019–2024; `data/guangdong_forestry_carbon_transactions.csv`) spanning provincial **PHCER**, national **CCER**, and international **VCS** standards, alongside structured interviews with 5 local institutions (Guangdong Academy of Forestry, Shaoguan, Enping, Longmen, and Xuwen environmental/forestry bureaus) and 408 valid municipal survey responses:

- **Extreme Market Concentration & Price Dispersion**: Shaoguan alone accounts for **~80%** of Guangdong's forestry carbon revenue (returning 95% of proceeds to village collectives), while unit prices diverge dramatically—from **14.95 RMB/t** (Heyuan terrestrial PHCER) to **336–485 RMB/t** (Enping/Shenzhen coastal mangrove blue carbon).
- **The Additionality & Methodology Funnel**: In Longmen County, out of **2.61 million mu** of total forestland, only **~60,000 mu (2.3%)** met strict methodology eligibility for carbon development—compounded by land-classification discrepancies between the 3rd National Land Survey and forestry inventory maps.
- **Cross-Regional Institutional Solutions**: The **Shenzhen–Enping mangrove partnership** demonstrates how developed urban hubs can export MRV technical capacity and auction demand to ecologically rich peripheral counties, while updated CCER guidelines cap third-party technical service fees at 10% to align stakeholder incentives.

---

## 3. Repository Structure

```bash
guangdong-forestry-carbon-offsets-pes/
├── README.md
├── data/
|   ├── GD_carbon2005_2030.csv           # carbon sink data of 21cities in GD
│   └── carbon_transactions.csv          # transactions data in GD
├── figures/
│   ├── guangdong_21cities_carbon_dynamics.png      
│   └── equilibrium_crowding_out.png      
└── src/
    ├── spatial_carbon_analysis.py
    └── carbon_market_equilibrium.py
```
---
## 4. Key References
> **[1]** Lin, B., & Ge, J. (2019). Valued forest carbon sinks: How much emissions abatement costs could be reduced in China? Journal of Cleaner Production, 224, 455–464.<br>
> **[2]** Tang, X., et al. (2018). Carbon pools in China's terrestrial ecosystems: New estimates based on an intensive field survey. PNAS, 115(16), 4021–4026. <br>
> **[3]** Wu, G., et al. (2025). A scale for evaluating the willingness of national forest farms to participate in forest carbon sink projects. Journal of Environmental Management, 374, 124087. <br>


