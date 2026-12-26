# Forestry Carbon Sinks: Spatial Potential, Partial-Equilibrium Crowding-Out, and Institutional Evidence from Guangdong

An interdisciplinary environmental economics project combining **21-city spatial land-use & carbon stock accounting (PLUS–InVEST, 2005–2030)**, **first-hand subnational institutional fieldwork**, and **partial-equilibrium carbon market modeling** across Guangdong Province, China (one of China's earliest subnational Emissions Trading System pilots).

---

## 1. Research Motivation
Nature-based Solutions (NbS), particularly forestry carbon sinks, offer cost-effective abatement pathways under carbon neutrality targets. However, deploying forestry offsets within regional carbon markets faces two core economic tensions:
1. **The Cost–Innovation Trade-Off**: Uncapped low-cost forestry offsets and fiscal subsidies (Payments for Ecosystem Services, PES) lower compliance costs, yet depress equilibrium permit prices and risk **crowding out direct industrial decarbonization**.
2. **Spatial Resource–Capability Mismatch**: Regions rich in ecological carbon stocks often lack fiscal budgets and technical MRV (Monitoring, Reporting, and Verification) capacity, whereas industrialized urban cores hold capital and abatement demand but little forest land.

---

## 2. Analytical Framework & Key Findings

### Pillar A: 21-City Spatial Carbon Accounting & Resource–Market Mismatch (2005–2030)
Coupling the **PLUS** (Patch-generating Land Use Simulation: Cellular Automata + Random Forest) and **InVEST** Carbon Storage models across all 21 prefecture-level cities in Guangdong (`data/guangdong_21cities_carbon_2005_2030.csv`), and cross-linking spatial endowments with 15 documented regional transactions (`data/guangdong_forestry_carbon_transactions.csv`):

- **Provincial Carbon Stock Erosion**: Total terrestrial forest and grassland carbon stock is projected to decline from **1,553.44 Mt C (2005)** to **1,536.72 Mt C (2030)**—a cumulative net loss of **-16.72 Mt C** driven primarily by urbanization squeezing forestland.
- **Acute Northern Depletion vs. Western Sink Expansion**: The **Northern Ecological Zone** (Shaoguan, Qingyuan, Meizhou, Heyuan, Yunfu) accounts for **54.4% (847.49 Mt C in 2023)** of Guangdong's terrestrial carbon stock yet experiences the sharpest projected net loss (**-21.47 Mt C** over 2005–2030, led by Shaoguan at -8.40 Mt C and Meizhou at -6.60 Mt C). Conversely, Western Guangdong and coastal mangrove corridors emerge as the primary net incremental sinks (**Zhanjiang +13.88 Mt C**, **Yangjiang +3.73 Mt C**, **Jiangmen +2.77 Mt C**).
- **Resource–Market Disconnect**: Cross-referencing city-level carbon stocks against verified ETS turnover reveals severe spatial misallocation—carbon-rich jurisdictions like Meizhou, Qingyuan, and Zhaoqing exhibit minimal market realization compared to Shaoguan and coastal blue-carbon pilots.

![21-City Carbon Dynamics and Resource-Market Mismatch](figures/guangdong_21cities_carbon_dynamics.png)

---

### Pillar B: Institutional Fieldwork & Subnational Market Microstructure
Combining **15 verified forestry & mangrove transactions (2019–2024; PHCER / CCER / VCS)** with structured interviews across 5 local agencies (Guangdong Academy of Forestry, Shaoguan, Enping, Longmen, and Xuwen forestry/environmental bureaus) and municipal stakeholder surveys ($N = 408$ valid responses):

- **Extreme Concentration & Price Dispersion**: Shaoguan accounts for ~80% of Guangdong's historical forestry carbon revenue (returning 95% of auction proceeds to village collectives), while transaction prices span from **14.95 RMB/t** (Heyuan terrestrial PHCER) to **336–485 RMB/t** (Enping/Shenzhen coastal mangrove blue carbon).
- **The Additionality & Methodology Funnel**: In Longmen County, out of **2.61 million mu** of total forestland, only **~60,000 mu (2.3%)** satisfied strict methodology eligibility for carbon credit development—compounded by land-classification inconsistencies between the 3rd National Land Survey and forestry inventory maps.
- **Cross-Regional Institutional Transfer**: The **Shenzhen–Enping mangrove partnership** illustrates how urbanized cores can export MRV technical capacity and auction demand to ecologically endowed peripheral jurisdictions, while revised national CCER rules cap third-party technical-service fees at 10%.

> *Data Ethics Note: Raw municipal civil-servant survey microdata ($N = 408$) and interview transcripts are retained confidentially in compliance with respondent anonymity agreements; only aggregated institutional insights and publicly verified transaction records are included in this repository.*

---

### Pillar C: Partial-Equilibrium Carbon Market Model (Stylized Numerical Verification)
Extending Lin & Ge (2019), we formulate a closed regional carbon market ($i = 1, \dots, n$) where each region minimizes compliance costs across direct industrial abatement ($R_i$), forestry carbon sinks ($F_i$), and permit trading ($Q_i$), subject to mandatory abatement $A_i$ and market clearing $\sum_{i=1}^n Q_i = 0$:

$$\min_{R_i, F_i, Q_i} \; a_i R_i^2 Y_i + b_i F_i^2 Y_i - s F_i + P Q_i \quad \text{s.t.} \quad R_i + F_i + Q_i \ge A_i$$

where $Y_i$ denotes regional GDP scale, $P$ is the equilibrium permit price, and $s \ge 0$ is an external fiscal PES subsidy per unit of forestry sink. First-order Lagrangian conditions yield:

$$R_i^* = \frac{P}{2 a_i Y_i}, \qquad F_i^* = \frac{P + s}{2 b_i Y_i}$$

A stylized 3-region numerical check (`src/carbon_market_equilibrium.py`) illustrates three policy mechanisms:
1. **Price Depression**: Uncapped offsets ($S2$) and fiscal PES ($S3$) strictly lower equilibrium permit prices ($P_1 > P_2 > P_3$).
2. **Direct Abatement Crowding-Out**: Because $\frac{\partial R_i^*}{\partial P} > 0$ and $\frac{\partial P}{\partial s} < 0$, uncapped offsets and subsidies strictly reduce direct industrial abatement ($R_{i,3}^* < R_{i,2}^* < R_{i,1}^*$).
3. **Dual-Track Calibration**: Although $P$ and $s$ act as additive financial substitutes in $F_i^*$, institutionally fiscal PES provides a risk-hedging floor against carbon price volatility and long forestry cycles—**provided market offsets face an explicit compliance cap (e.g., 10% in Guangdong ETS)** to preserve industrial decarbonization incentives.

![Equilibrium Price and Abatement Crowding-Out](figures/equilibrium_crowding_out.png)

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


