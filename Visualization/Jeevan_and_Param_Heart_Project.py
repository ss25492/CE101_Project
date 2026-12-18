import io
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split

p = 'heart.csv'

if not os.path.exists(p):
    from google.colab import files
    uploaded = files.upload()
    p = next(iter(uploaded))

df = pd.read_csv(p)
if df.shape[1] == 1:
    with open(p, 'r', encoding='utf-8-sig') as f:
        s = [l.strip().strip('"') for l in f if l.strip()]
    df = pd.read_csv(io.StringIO('\n'.join(s)))

print('Shape:', df.shape)
print('Duplicate rows:', df.duplicated().sum())
print('Missing values:', df.isna().sum().sum())
print('Unique values in discrete columns:')
for c in ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal', 'target']:
    print(f'  {c}: {sorted(df[c].dropna().unique().tolist())}')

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
print(df.describe().round(2).T)

# Lab 3 visualisations
sns.set_theme(style='whitegrid', rc={'figure.figsize': (10, 6)})

sex = df['sex'].map({0: 'Female', 1: 'Male'})
target = df['target'].map({0: 'Disease', 1: 'No Disease'})

fig, axes = plt.subplots(1, 3, figsize=(13, 4))
df['target'].map({0: 'Disease (0)', 1: 'No Disease (1)'}).value_counts().plot.pie(autopct='%1.1f%%', ylabel='', title='Target', ax=axes[0])
sex.value_counts().plot.pie(autopct='%1.1f%%', ylabel='', title='Sex', ax=axes[1])
df['Exercise_Angina'].map({0: 'No', 1: 'Yes'}).value_counts().plot.pie(autopct='%1.1f%%', ylabel='', title='Exercise Angina', ax=axes[2])
plt.tight_layout()
plt.show()

sns.histplot(data=df, x='age', bins=10).set(title='Age Distribution', xlabel='Age (years)', ylabel='Number of Patients')
plt.show()

sns.kdeplot(data=df, x='age', hue=sex, fill=True, common_norm=False).set(title='Density Plot of Age by Sex', xlabel='Age (years)')
plt.show()

sns.countplot(x=target, hue=target, palette='Set2', legend=False).set(title='Heart Disease Distribution', xlabel='Heart Disease Status', ylabel='Number of Patients')
plt.show()

sns.countplot(x=sex, hue=target, palette='Set2').set(title='Heart Disease by Sex', xlabel='Sex', ylabel='Number of Patients')
plt.legend(title='Heart Disease')
plt.show()

sns.boxplot(data=df, x=target, y='Cholesterol', hue=target, palette='Set2', legend=False).set(title='Cholesterol Levels by Heart Disease', xlabel='Heart Disease Status', ylabel='Cholesterol (mg/dL)')
plt.show()

sns.scatterplot(data=df, x='age', y='Max_Heart_Rate', hue=target, palette='Set2', alpha=0.7).set(title='Age vs Maximum Heart Rate', xlabel='Age (years)', ylabel='Maximum Heart Rate (bpm)')
plt.legend(title='Heart Disease')
plt.show()

cats = ['Major_Vessels', 'Chest_Pain_Type', 'Exercise_Angina', 'Thalassemia', 'St_Slope', 'sex']
fig, axes = plt.subplots(2, 3, figsize=(14, 8))
for ax, c in zip(axes.flat, cats):
    sns.countplot(data=df, x=c, hue='target', ax=ax)
plt.tight_layout()
plt.show()

nums = ['age', 'Max_Heart_Rate', 'St_Depression', 'Resting_BP', 'Cholesterol']
fig, axes = plt.subplots(2, 3, figsize=(14, 7))
for ax, c in zip(axes.flat, nums):
    sns.histplot(data=df, x=c, hue='target', kde=True, ax=ax)
axes.flat[-1].axis('off')
plt.tight_layout()
plt.show()

corr = df.corr()
plt.figure(figsize=(12, 9))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, linewidths=0.5).set(title='Correlation Heatmap of Heart Disease Dataset')
plt.tight_layout()
plt.show()

corr['target'].drop('target').sort_values().plot.barh(figsize=(8, 5), title='Correlation with Target')
plt.axvline(0, color='black', linewidth=0.8)
plt.tight_layout()
plt.show()

# Lab 4 Task 1: groupby risk factors
print(df.groupby('target').mean().round(2).T)

g = df.assign(disease=(df['target'] == 0).astype(int))
print(g.groupby(['Major_Vessels', 'Exercise_Angina'])['disease'].agg(['count', 'mean']).round(2))
print(g.groupby(['sex', 'Thalassemia'])['disease'].agg(['count', 'mean']).round(2))

print(g.groupby('Chest_Pain_Type').agg(
    patients=('target', 'count'),
    disease_rate=('disease', 'mean'),
    avg_age=('age', 'mean'),
    avg_max_hr=('Max_Heart_Rate', 'mean'),
    avg_st_dep=('St_Depression', 'mean'),
).round(2))

# Lab 4 Task 2: age exploration
print(df.corr()['age'].drop('age').sort_values().round(2))

age_grp = pd.cut(df['age'], bins=[28, 40, 50, 60, 70, 80], labels=['<40', '40-49', '50-59', '60-69', '70+'], right=False)
print(g.groupby(age_grp, observed=False).agg(
    patients=('target', 'count'),
    disease_rate=('disease', 'mean'),
    avg_max_hr=('Max_Heart_Rate', 'mean'),
    avg_bp=('Resting_BP', 'mean'),
    avg_chol=('Cholesterol', 'mean'),
    avg_vessels=('Major_Vessels', 'mean'),
).round(2))

cols = ['Max_Heart_Rate', 'Resting_BP', 'Cholesterol', 'St_Depression']
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for ax, c in zip(axes.flat, cols):
    sns.scatterplot(data=df, x='age', y=c, hue='target', alpha=0.75, ax=ax)
plt.tight_layout()
plt.show()

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
sns.barplot(x=age_grp, y=g['disease'], errorbar=None, ax=axes[0])
axes[0].set(title='Disease Rate by Age Group', xlabel='age_group', ylabel='disease_rate')

sns.boxplot(data=df, x='Major_Vessels', y='age', ax=axes[1])
axes[1].set_title('Age by Major Vessels')

sns.boxplot(data=df, x='Chest_Pain_Type', y='age', hue='target', ax=axes[2])
axes[2].set_title('Age by Chest Pain & Target')

plt.tight_layout()
plt.show()

# Lab 4 Task 3: stratified 70/15/15 split
X = df.drop(columns='target')
y = df['target']

# 70/15/15 stratified split so class balance stays the same
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.30, stratify=y, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.50, stratify=y_temp, random_state=42)

# make sure no rows overlap between splits
assert set(X_train.index).isdisjoint(X_val.index)
assert set(X_train.index).isdisjoint(X_test.index)
assert set(X_val.index).isdisjoint(X_test.index)

print('Train:', X_train.shape, 'Val:', X_val.shape, 'Test:', X_test.shape)
print('\nTraining\n', y_train.value_counts(normalize=True).round(3))
print('\nValidation\n', y_val.value_counts(normalize=True).round(3))
print('\nTesting\n', y_test.value_counts(normalize=True).round(3))
