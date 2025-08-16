import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('Nice.csv')
df.head()
df.info()
df.describe()
df.columns
sns.pairplot(df)