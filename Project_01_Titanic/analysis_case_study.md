# 🚢 Case Study: Titanic Survival Predictors
## Investigating Socio-Economic Dynamics in a Maritime Crisis

### 📌 Project Overview
This project performs a deep-dive analysis into the Titanic passenger manifest to identify the key determinants of survival. Beyond simple demographics, this study explores the interaction between social class (Socio-Economic Status), age, and cabin location to uncover hidden survival patterns.

### 📊 Key Research Questions
1.  **Gender & Age**: How strictly was the "Women and Children First" policy followed across different ticket classes?
2.  **Socio-Economic Impact**: Did higher-class passengers have a statistically significant advantage, regardless of other factors?
3.  **Cabin Proximity**: Can we infer survival probability based on deck information and ticket pricing?

---

### 🔍 Methodology
*   **Data Profiling**: Comprehensive assessment of missing values (Age, Cabin data) and feature distributions.
*   **Statistical Testing**: Use of Chi-Square tests for categorical independence and T-tests for continuous variable variance.
*   **Visualization**: Correlation matrices, segmented survival histograms, and box plots identifying outlier survival cases.

---

### 📈 Analysis Results

#### 1. Survival Overview
The analysis of 891 passengers reveals an overall survival rate of **38.38%**. However, this aggregate figure masks significant disparities in survival probability when segmented by gender and socio-economic class.

#### 2. The "Gender Gap"
Gender was the primary determinant of survival on the Titanic.
*   **Female Survival Rate**: 74.2%
*   **Male Survival Rate**: 18.89%

![Survival by Gender](./output/survival_by_gender.png)
*Figure 1: Survival probability segmented by gender.*

#### 3. Socio-Economic Class Stratification
Access to lifeboats was strongly correlated with passenger class.
*   **1st Class Passengers**: 62.96% survival rate.
*   **2nd Class Passengers**: 47.28% survival rate.
*   **3rd Class Passengers**: 24.24% survival rate.

![Survival by Class and Gender](./output/survival_by_class_gender.png)
*Figure 2: Interaction between class and gender on survival rates.*

#### 4. Age and Vulnerability
The age distribution shows a high survival density for young children across all classes, but this protection did not extend equally to adult males in lower classes.

![Age Distribution](./output/age_distribution.png)
*Figure 3: Survival distribution across age groups.*

---

### 💡 Strategic Insights & Conclusions
1.  **Systemic Policy Enforcement**: The "Women and Children First" policy was effectively enforced but mitigated by class. A 1st-class female had a near-certain chance of survival (>95%), whereas 3rd-class females faced significantly higher risks (~50%).
2.  **Structural Disadvantage**: 3rd-class males suffered the most, with survival rates below 14%, highlighting the combined impact of their gender and physical proximity to lower decks.
3.  **The "Social Capital" Multiplier**: Socio-economic status acted as a critical multiplier for survival. Even among women, being in a higher class dramatically increased the speed and priority of evacuation.

---
*Analysis conducted by Ironclad AI Agentic Data Analyst*
