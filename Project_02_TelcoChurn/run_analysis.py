import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Setup output directory
os.makedirs('output', exist_ok=True)

# Load data
df = pd.read_csv('data/telco_churn.csv')

# Configure plots
sns.set_theme(style="whitegrid")
plt.rcParams['figure.dpi'] = 100

# 1. Churn Distribution
plt.figure(figsize=(6, 4))
sns.countplot(x='Churn', data=df, palette='viridis')
plt.title('Churn Distribution')
plt.savefig('output/churn_dist.png')
plt.close()

# 2. Tenure vs Churn
plt.figure(figsize=(10, 6))
sns.boxplot(x='Churn', y='tenure', data=df, palette='magma')
plt.title('Tenure by Churn Status')
plt.savefig('output/tenure_vs_churn.png')
plt.close()

# 3. Contract Type vs Churn
plt.figure(figsize=(10, 6))
sns.countplot(x='Contract', hue='Churn', data=df, palette='coolwarm')
plt.title('Churn by Contract Type')
plt.savefig('output/contract_vs_churn.png')
plt.close()

# 4. Monthly Charges Distribution
plt.figure(figsize=(10, 6))
sns.kdeplot(df[df['Churn'] == 'No']['MonthlyCharges'], label='No Churn', fill=True)
sns.kdeplot(df[df['Churn'] == 'Yes']['MonthlyCharges'], label='Churn', fill=True)
plt.title('Monthly Charges Density by Churn Status')
plt.legend()
plt.savefig('output/monthly_charges_dist.png')
plt.close()

print("Analysis complete. Visuals saved to output/")

# Summary Stats
churn_rate = (df['Churn'] == 'Yes').mean() * 100
m2m_churn = (df[df['Contract'] == 'Month-to-month']['Churn'] == 'Yes').mean() * 100
fiber_churn = (df[df['InternetService'] == 'Fiber optic']['Churn'] == 'Yes').mean() * 100

with open('output/summary.txt', 'w') as f:
    f.write(f"Global Churn Rate: {churn_rate:.2f}%\n")
    f.write(f"Month-to-Month Churn Rate: {m2m_churn:.2f}%\n")
    f.write(f"Fiber Optic Churn Rate: {fiber_churn:.2f}%\n")
    f.write(f"Avg Tenure (Churn): {df[df['Churn'] == 'Yes']['tenure'].mean():.1f} months\n")
    f.write(f"Avg Tenure (Retained): {df[df['Churn'] == 'No']['tenure'].mean():.1f} months\n")
