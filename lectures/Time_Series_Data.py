import pandas as pd


df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\ufo.csv')
print(df)
print(df.dtypes)
print(df.loc[0,'Time'])
df['Time'] = pd.to_datetime(df.loc[:,'Time'])
print(df)
print(df.dtypes)

ts = pd.to_datetime('2000/10/28')
s=df.loc[df.Time >= ts,:]
print(s)

ts1 = pd.to_datetime('1995/03/01')
ts2 = pd.to_datetime('1995/03/06')
s=df.loc[(df.Time >ts1 )&(df.Time <ts2 ),:]
print(s)

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\cryptodata.csv')
print(df)
print(df.dtypes)

print(pd.to_datetime(df.loc[:,'Date'],format='%Y-%m-%d %I-%p'))
# print(df['Date'].dt.day_name())
# df['dayofweek'] = df['Date'].dt.day_name()
# print(df)

print(df['Date'].min())
print(df['Date'].max())
# print(df['Date'].min()-df['Date'].max())

df.index = df['Date']
print(df.head())
print("##############################")
# df.set_index('Date', inplace=True)
# ts = pd.to_datetime('2019-07-01')
# s=df.loc['Date']
# print(s)
df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\cryptodata.csv')
print(df)
# print(df.loc[:,'Close'])
# print(df.loc[: ,'Close'].resample('D').mean())



################### pivot tables

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\pivot_weather2.csv')
print(df)

print(df.pivot(index='city', columns='humidity'))

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\pivot_std1.csv')
print(df)
print(df.pivot_table(index='gender', columns='sport'))
print(df.pivot_table(index='gender', columns='sport', margins=True))
