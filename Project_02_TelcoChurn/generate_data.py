import pandas as pd
import numpy as np
import os

# Create data directory
os.makedirs('data', exist_ok=True)

# Set seed for reproducibility
np.random.seed(42)

# Generate synthetic Telco Churn data
n_samples = 7043
data = {
    'customerID': [f'{i:04d}-ID' for i in range(n_samples)],
    'gender': np.random.choice(['Female', 'Male'], n_samples),
    'SeniorCitizen': np.random.choice([0, 1], n_samples, p=[0.8, 0.2]),
    'Partner': np.random.choice(['Yes', 'No'], n_samples),
    'Dependents': np.random.choice(['Yes', 'No'], n_samples),
    'tenure': np.random.randint(0, 73, n_samples),
    'PhoneService': np.random.choice(['Yes', 'No'], n_samples, p=[0.9, 0.1]),
    'MultipleLines': np.random.choice(['Yes', 'No', 'No phone service'], n_samples),
    'InternetService': np.random.choice(['DSL', 'Fiber optic', 'No'], n_samples),
    'OnlineSecurity': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'OnlineBackup': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'DeviceProtection': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'TechSupport': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'StreamingTV': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'StreamingMovies': np.random.choice(['Yes', 'No', 'No internet service'], n_samples),
    'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], n_samples),
    'PaperlessBilling': np.random.choice(['Yes', 'No'], n_samples),
    'PaymentMethod': np.random.choice(['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'], n_samples),
    'MonthlyCharges': np.random.uniform(18.25, 118.75, n_samples).round(2),
    'TotalCharges': np.zeros(n_samples), # Derived below
}

df = pd.DataFrame(data)
# Simple logic for TotalCharges and Churn probability
df['TotalCharges'] = (df['tenure'] * df['MonthlyCharges']).round(2)

# Higher churn for Month-to-month, Fiber optic, and high MonthlyCharges
churn_prob = 0.2
churn_prob += np.where(df['Contract'] == 'Month-to-month', 0.3, -0.1)
churn_prob += np.where(df['InternetService'] == 'Fiber optic', 0.2, 0)
churn_prob += np.where(df['tenure'] < 12, 0.2, -0.1)
churn_prob = np.clip(churn_prob, 0, 1)

df['Churn'] = np.random.binomial(1, churn_prob)
df['Churn'] = df['Churn'].apply(lambda x: 'Yes' if x == 1 else 'No')

df.to_csv('data/telco_churn.csv', index=False)
print(f"Generated {n_samples} samples and saved to data/telco_churn.csv")
