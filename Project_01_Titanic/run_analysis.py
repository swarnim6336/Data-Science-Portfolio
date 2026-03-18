import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set paths
data_path = r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_01_Titanic\data\titanic.csv'
output_dir = r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_01_Titanic\output'
os.makedirs(output_dir, exist_ok=True)

# Load data
df = pd.read_csv(data_path)

# 1. Survival by Gender
plt.figure(figsize=(8, 6))
sns.barplot(x='Sex', y='Survived', data=df, palette='viridis')
plt.title('Survival Rate by Gender')
plt.savefig(os.path.join(output_dir, 'survival_by_gender.png'))
plt.close()

# 2. Survival by Pclass and Sex
plt.figure(figsize=(10, 6))
sns.barplot(x='Pclass', y='Survived', hue='Sex', data=df, palette='magma')
plt.title('Survival Rate by Class and Gender')
plt.savefig(os.path.join(output_dir, 'survival_by_class_gender.png'))
plt.close()

# 3. Age Distribution of Survivors vs Non-Survivors
plt.figure(figsize=(10, 6))
sns.histplot(data=df, x='Age', hue='Survived', kde=True, bins=30, palette='coolwarm')
plt.title('Age Distribution of Survivors vs Non-Survivors')
plt.savefig(os.path.join(output_dir, 'age_distribution.png'))
plt.close()

# 4. Correlation Heatmap
cols_to_corr = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
corr_matrix = df[cols_to_corr].corr()
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='RdBu_r', center=0)
plt.title('Correlation Matrix of Key Features')
plt.savefig(os.path.join(output_dir, 'correlation_matrix.png'))
plt.close()

# 5. Extract Key Insights
total_passengers = len(df)
overall_survival = (df['Survived'].mean() * 100).round(2)
female_survival = (df[df['Sex'] == 'female']['Survived'].mean() * 100).round(2)
male_survival = (df[df['Sex'] == 'male']['Survived'].mean() * 100).round(2)
pclass_survival = df.groupby('Pclass')['Survived'].mean() * 100

with open(os.path.join(output_dir, 'analysis_summary.txt'), 'w') as f:
    f.write(f"Titanic Survival Analysis Summary\n")
    f.write(f"=================================\n\n")
    f.write(f"Total Passengers Analyzed: {total_passengers}\n")
    f.write(f"Overall Survival Rate: {overall_survival}%\n\n")
    f.write(f"Gender Insights:\n")
    f.write(f"- Female Survival Rate: {female_survival}%\n")
    f.write(f"- Male Survival Rate: {male_survival}%\n\n")
    f.write(f"Class Insights:\n")
    f.write(f"- 1st Class Survival: {pclass_survival[1].round(2)}%\n")
    f.write(f"- 2nd Class Survival: {pclass_survival[2].round(2)}%\n")
    f.write(f"- 3rd Class Survival: {pclass_survival[3].round(2)}%\n\n")
    f.write(f"Key Interaction:\n")
    f.write(f"The 'Women and Children First' policy is clearly visible, but social class served as a powerful secondary filter.\n")
    f.write(f"1st Class females had a near-certain survival probability, while 3rd class males faced the lowest survival rates.\n")

print(f"✅ Analysis complete. Outputs saved to: {output_dir}")
