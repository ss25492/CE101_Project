import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.offline as py


import warnings
warnings.filterwarnings('ignore')

import plotly.graph_objs as go

PATH = './Input/heart_cleaned.csv'
df = pd.read_csv(PATH)
df.head()

num_cont_feat = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
cat_feat = ['sex', 'cp', 'fbs', 'restecg', 'exercise_induced_angina', 'slope', 'ca', 'thal']


df['sex'] = df['sex'].apply(lambda x: 'male' if x == 1 else 'female')
df['exercise_induced_angina'] = df['exercise_induced_angina'].map({1: 'Yes', 0:'No'})

plt.rcParams['figure.figsize']= (12,8) # figure size
sns.set_style('darkgrid') # Style


df['age'].hist(grid=True, bins=10); 
plt.title('Age distribuition')

plt.show()