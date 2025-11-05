import pandas as pd

data = {'Name': ['A', 'B', None, 'D'], 'Age': [21, None, 19, 23]}
df = pd.DataFrame(data)

df['Name'] = df['Name'].fillna('Unknown')
df['Age'] = df['Age'].fillna(df['Age'].mean())

print(df)
