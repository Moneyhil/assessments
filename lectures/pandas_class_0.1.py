import numpy as np
import pandas as pd 
df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupdata.csv')
print(df)
df.set_index(keys='roll no', drop=True,inplace=True)
print(df.head())
df.reset_index
print(df.head)
print("#########################")
df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupdata.csv')
print(df)
df_sorted= df.sort_values('age')
print(df_sorted)
df1 =df_sorted[['roll no','gender','age']].head()
print(df1)
df2 = df_sorted[::5]
print(df2)
# this will show the positional indiecs 2,,4 & 1 and show its colums data
df4=df_sorted.iloc[[2],:]
print(df4)
df3=df_sorted.iloc[[2,4,1],:]
print(df3)
#[row,column]
df2 = df_sorted.iloc[3:5,:]
print(df2)
df2 = df_sorted.iloc[2:4,:]
print(df2)
print("###########################")
df5 = df_sorted.iloc[[3,0],[1,5]]
print(df5)
# slecting all value under the column justt give name "lablel" with loc
df6 = df_sorted.loc[:,'name']
print(df6)

df7 = df_sorted.loc[:,'address':'name']
print(df7)
df7 = df_sorted.loc[:,'address':'name':2]
print(df7)


print("###########################################")
df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupdata.csv')
print(df)
print(df[df.age >40])

print(df.loc[df.age>40])

print(df[(df.age >40)& (df.address == 'Multan')])
print(df[(df.address == 'Karachi') | (df.address == 'Sialkot')])

print(df[df.address.isin(['Karachi','Peshawar','Islamabad'])])
#to check only data which is in float type
df.select_dtypes(include='float64')