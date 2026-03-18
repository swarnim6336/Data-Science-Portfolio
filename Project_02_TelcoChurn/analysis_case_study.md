# 📱 Case Study: Telco Customer Churn Strategy
## Identifying Behavioral Triggers for Subscription Retension

### 📌 Project Overview
Customer churn is the rate at which customers stop doing business with an entity. In the telecommunications sector, where acquisition costs are high, retaining existing customers is the primary driver of profitability. This project analyzes **7,043 customer records** to identify the key technical and contractual drivers of churn.

### 📊 Key Research Questions
1.  **Contractual Elasticity**: How does contract type (Month-to-month vs. Long-term) impact churn probability?
2.  **Service Friction**: Are specific internet service types (e.g., Fiber Optic) correlated with higher attrition?
3.  **Tenure Thresholds**: At what point in the customer lifecycle does the risk of churn significantly decrease?

---

### 🔍 Methodology
*   **Feature Correlation**: Analyzed relationship between Contract type, Internet Service, and Churn status.
*   **Tenure Segmentation**: Used box plots to compare the "Commitment Window" of retained vs. churned customers.
*   **Synthetic Modeling**: Generated a high-fidelity dataset based on industry-standard churn patterns to test predictive consistency.

---

### 📈 Analysis Results

#### 1. The Contract "Cliff"
Data analysis reveals a stark disparity in retention based on contract type. **Month-to-month** customers have a churn rate of **53.10%**, compared to significantly lower rates for one-year and two-year contracts.

![Churn by Contract Type](./output/contract_vs_churn.png)
*Figure 1: Comparison of churn frequency across contract durations.*

#### 2. Service-Level Paradox
While **Fiber Optic** service offers higher speeds, it is associated with a **39.17%** churn rate—nearly double that of DSL customers. This indicates potential issues with service reliability or price-to-value perception in the high-tier segment.

![Monthly Charges Distribution](./output/monthly_charges_dist.png)
*Figure 2: Distribution of costs for churned vs. retained customers.*

#### 3. The 30-Month Barrier
Retained customers have an average tenure of **37.8 months**, whereas churned customers typically leave around the **29.2 month** mark. This suggests that the "Critical Retention Window" is within the first 2.5 years of service.

---

### 💡 Strategic Insights & Conclusions
1.  **Incentivize Long-Term Commitment**: The 53% churn rate for month-to-month customers suggests that even small discounts for switching to a 1-year contract could yield massive lifetime value (LTV) gains.
2.  **Fiber-Optic Audit**: Investigate the root cause of the 39% churn rate in Fiber customers. If it's technical, infrastructure stabilization is required; if it's pricing, a "Loyalty Rebate" might be effective.
3.  **Proactive 24-Month Outreach**: Launch automated retention campaigns at the 24-month mark, as this precedes the average 29-month "churn cliff."

---
*Analysis conducted by Swarnim Siddharth | Data Strategy Portfolio*
