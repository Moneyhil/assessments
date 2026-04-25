import pandas as pd
import numpy as np

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupdata.csv')
print(df)
df.loc[2,['subj1','subj2']] = [100,100]
print(df.head())
df['subj1'] = df['subj1'].apply(lambda x : x+5)
print(df)
df_numeric = df.loc[:,['age','subj1','subj2']]
ab = df_numeric.loc[0].apply(lambda x : x+5)
print(ab.head())
# ab = df_numeric.loc[0].applymap(lambda x : x+5)
# print(ab.head())
df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\group-marks.csv')
print(df)
df1 = pd.get_dummies(df[['gender']])
print(df1.head())
df1 = pd.get_dummies(df[['gender']], drop_first=True)
print(df1.head())
# df3 = df1.join(df1['gender_male'])
# print(df3.head())


print(df.shape)
df9 = df.dropna()
print(df9.head())


df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupbydata2.csv')
print(df)
lh = df.loc[df.city=='lahore',:].temperature.min()
# s = pd.Series(data = [lh]),index = ['l_min']

dfgb = df.groupby('city')
print(dfgb)

print(df.groupby('city').get_group('lahore').temperature.min())
print(df.groupby('city').temperature.min())

df = pd.read_csv(r'D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\so_survey_subset.csv',index_col='Respondent')
print(df)
print(df.shape)
# df9 = df.groupby('Country').get_group('Pakistan')._get_value('Whatsapp')
# print(df9)

df_temp = pd.DataFrame({
    'city':['Lahore','Murree','Peshawar','Sialkot'],
    'temperature':[44,14,29,32],
    'humidity':[95,44,33,88]
})
print(df_temp)
df_hum = pd.DataFrame({
    'city':['Lahore','Murree','Peshawar','Sialkot','lahore'],
    'humidity':[95,44,56,88,0],
    'temperature':[44,14,19,32,0],
})
print(df_hum)

d1 = pd.merge(df_temp,df_hum,how = 'inner')
print(d1)
d2 = pd.merge(df_temp,df_hum,on ='city',how = 'inner',indicator=True)
print(d2)
d3 = pd.merge(df_temp,df_hum,on ='city',how = 'outer',indicator=True)
print(d3)
d3 = pd.merge(df_temp,df_hum,on ='city',how = 'right',indicator=True)
print(d3)
d3 = pd.merge(df_temp,df_hum,on ='city',how = 'left',indicator=True)
print(d3)
d2 = pd.merge(df_temp,df_hum,on ='city',how = 'inner', suffixes=('_left','_rigth'))
print(d2)

df1 = pd.concat([df_hum,df_temp],join='outer')
print(d1)
df1 = pd.concat([df_hum,df_temp],axis = 1)
print(d1)
df1 = pd.concat([df_hum,df_temp],axis = 0)
print(d1)