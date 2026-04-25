import pandas as pd

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\cryptodata.csv')
print(df)
df['Date']=pd.to_datetime(df.loc[:,'Date'],format='%Y-%m-%d %I-%p')
df.index = df['Date']
