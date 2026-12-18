import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

p = 'heart.csv'

if not os.path.exists(p):
    from google.colab import files
    uploaded = files.upload()
    p = next(iter(uploaded))

df = pd.read_csv(p)

print('Shape:', df.shape)
print('Duplicate rows:', df.duplicated().sum())
print('Missing values:', df.isna().sum().sum())
print('Unique values in discrete columns:')

for c in ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal', 'target']:
    print(f'{c}: {sorted(df[c].dropna().unique().tolist())}')
df = df.rename(columns={
    'cp': 'Chest_Pain_Type',
    'trestbps': 'Resting_BP',
    'chol': 'Cholesterol',
    'fbs': 'Fasting_Blood_Sugar',
    'restecg': 'Resting_ECG',
    'thalach': 'Max_Heart_Rate',
    'exang': 'Exercise_Angina',
    'oldpeak': 'St_Depression',
    'slope': 'St_Slope',
    'ca': 'Major_Vessels',
    'thal': 'Thalassemia'
})

df = df.drop_duplicates()
print('Shape after removing duplicates:', df.shape)

df = df.replace({
    'Major_Vessels': {4: np.nan},
    'Thalassemia': {0: np.nan}
})

missing = df.isna().sum()
print('Missing values after replacement:')
print(missing[missing > 0])

df = df.dropna().reset_index(drop=True)
df = df.astype({'Major_Vessels': int, 'Thalassemia': int})

print('Final cleaned shape:', df.shape)
print('Remaining nulls:', df.isna().sum().sum())

df.to_csv('heart_cleaned.csv', index=False)

display(df.describe().round(2).T)
sns.set_theme(style='darkgrid', rc={'figure.figsize': (10, 6)})

sex = df['sex'].map({0: 'Female',  1: 'Male'})
target = df['target'].map({1: 'No Disease', 0: 'Disease'})

#Age distrubition
sns.histplot(data=df, x='age', bins=10).set(title='Age Distribution', xlabel='Age (years)', ylabel='Number of Patients')
plt.show()
#Age distribution by sex
sns.kdeplot(data=df, x='age', hue=sex, fill=True, common_norm=False).set(title='Density Plot of Age by Sex', xlabel='Age (years)')
plt.show()
#Heart disease distribution
sns.countplot(x=target, hue=target, palette='Set2', legend=False).set(title='Heart Disease Distribution', xlabel='Heart Disease Status', ylabel='Number of Patients')
plt.show()
#Sex distribution
sex_counts = sex.value_counts().sort_index()
plt.figure(figsize=(7, 7))
plt.pie(sex_counts, labels=sex_counts.index, autopct='%1.1f%%', colors=['lightpink', 'skyblue'], startangle=90)
plt.title('Sex Distribution of Patients')
plt.show()
#Heart disease by sex
sns.countplot(x=sex, hue=target, palette='Set2').set(title='Heart Disease by Sex', xlabel='Sex', ylabel='Number of Patients')
plt.legend(title='Heart Disease')
plt.show()
#Cholesterol levels by heart disease
sns.boxplot(data=df, x=target, y='Cholesterol', hue=target, palette='Set2', legend=False).set(title='Cholesterol Levels by Heart Disease', xlabel='Heart Disease Status', ylabel='Cholesterol (mg/dL)')
plt.show()
#Age versus maximum heart rate
sns.scatterplot(data=df, x='age', y='Max_Heart_Rate', hue=target, palette='Set2', alpha=0.7).set(title='Age vs Maximum Heart Rate', xlabel='Age (years)', ylabel='Maximum Heart Rate (bpm)')
plt.legend(title='Heart Disease')
plt.show()
#Correlation heatmap
plt.figure(figsize=(16, 10))
sns.heatmap(df.corr(), annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1, linewidths=0.5).set(title='Correlation Heatmap of Heart Disease Dataset')
plt.tight_layout()
plt.show()
