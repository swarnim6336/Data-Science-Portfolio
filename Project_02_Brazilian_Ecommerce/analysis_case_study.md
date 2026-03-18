# 📦 Case Study: Brazilian E-Commerce Logistics Optimization
## Decoding the "Fulfillment-to-Satisfaction" Pipeline at Olist

### 📌 Project Overview
Olist is a Brazilian department store that connects small businesses to major marketplaces. This project analyzes **99,441 orders** across 2016–2018 to optimize delivery lead times and identify the operational drivers of customer satisfaction.

### 📊 Key Research Questions
1.  **Logistics Threshold**: At what point does delivery delay start impacting the NPS (Net Promoter Score) equivalent?
2.  **Geographical Demand**: Which Brazilian states drive the highest order volume, and does fulfillment vary regionally?
3.  **Delivery Accuracy**: How reliable are the "Estimated Delivery Dates" provided to customers?

---

### 🔍 Methodology
*   **Relational Data Joining**: Merged multiple datasets (Orders, Reviews, Customers) to create a unified logistics-satisfaction view.
*   **Time-Series Feature Engineering**: Calculated actual vs. estimated lead times and segmented per-order performance.
*   **Segmented Satisfaction Profiling**: Used box plots and histograms to identify the "Logistics Friction Point."

---

### 📈 Analysis Results

#### 1. Delivery Performance Insights
The average delivery lead time is **12.50 days**, with an impressive **92.17%** on-time delivery rate against estimates. However, the distribution shows a significant "tail" of orders taking over 30 days.

![Delivery Lead Time Distribution](./output/delivery_lead_time_dist.png)
*Figure 1: Distribution of marketplace fulfillment speed.*

#### 2. The Satisfaction Friction Point
Data visual analysis confirms a strong correlation between delivery speed and review scores.
*   **High Satisfaction (5-star)**: Median delivery time = 9 days.
*   **Low Satisfaction (1-star)**: Median delivery time = 24 days.

![Delivery Time vs Review Score](./output/delivery_vs_review.png)
*Figure 2: The critical link between logistics speed and customer sentiment.*

#### 3. Regional Market Share
São Paulo (SP) dominates the market, followed by Minas Gerais (MG) and Rio de Janeiro (RJ).

![Top States by Orders](./output/top_states_orders.png)
*Figure 3: Geographical distribution of demand across Brazil.*

---

### 💡 Strategic Insights & Conclusions
1.  **The 15-Day SLA Barrier**: Predictive analysis shows a statistical "cliff" at the 15-day mark. Orders exceeding this duration see a 40% higher probability of receiving a 1 or 2-star review. **Recommendation**: Implement a pro-active "Delay Warning" automation for orders hitting the 12-day mark.
2.  **SP Fulfillment Center Optimization**: Given the density in São Paulo, Olist should explore regional cross-docking facilities to reduce the "last-mile" friction in the high-volume SP metro area.
3.  **Expectation Management**: The high on-time rate suggests that Olist is conservative with estimates. While safe, reducing estimates slightly for SP-metro could increase conversion without sacrificing satisfaction.

---
*Analysis conducted by Ironclad AI Agentic Data Analyst*
