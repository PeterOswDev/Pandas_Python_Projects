import pandas as pd
import numpy as np

df = pd.Series(data = [1,2,3,4,5])
print(df)
df = df.drop(1)
print(df)
print(df.iloc[1])
print(df.loc[2])

df = df + 2
print(df)
print("****************")
df = pd.Series(data = [1,2,3,4,5], index=["arek","marek","darek","jarek", "arek"])
print(df)
print(df['arek'])
print(df.loc['arek'])
print(df.iloc[4])
x = df.loc['arek'].iloc[1]
print(x)

x = int(x)
print(x)
print(sum(df))
print(np.std(df["arek"]))
print(df.describe())
print(df.describe(percentiles=[0.1,0.5,0.9]))
print(df.info())

print("****************")

df = pd.DataFrame(data = [[1,2], [3,4], [5,6]],
                  index = ['arek', 'darek', 'marek'],
                  columns = ['zl', '$'])

print(df)
print(df.info())
df['zl'] *=.1
print(df)
print(df['zl'])
print(df.zl)
print(df['zl']['arek'])
print(df['zl'][['arek', 'darek']])
print("****************")

print(np.std(df['zl']))
print(df.describe())
print(df['zl'].describe())
print(df.columns)
print(df.index)
df['razem_zl'] = df['zl'] + df['$']*4
print(df)
print("****************")
print(df.loc[['arek', 'darek'], 'zl'])
print(df.iloc[0:3,0]) # najpierw wiersz, nastepnie kolumna
print(df.drop('zl', axis=1))
print(df)
print("***************")
print(df.drop('arek', axis=0))
print(df)

df1 = df
df.loc['jarek'] = [10, 'dwanascie', True]
print(df)
print(df1)
print(df.info())
print(df.describe(include='all'))

df['$'] = df['$'].astype('string')
print(df1.info())


print()



