import pandas as pd

print(pd.__version__)

# df_titanic = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\titanic3.csv")
# print(df_titanic) 


people = {
    "name" : ["manahil","ahsan"],
    "age": [23,44],
    "bg": ["A-","O+"],
    "cell": ["321-323","094-232"]
}
people
df = pd.DataFrame(people)
print(df)

# df_people = pd.read_csv('D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\people.csv')
# print(df_people)


# myseries = df_people['name']
# print(myseries)

# axis-1 is rows
# axis-0 is colomuns 


import numpy as np 
list1 = ['kiran', 'khursheed','aqsa','','sana']
index1 = ['M00','M01','M02','M03','M04']

s = pd.Series(data= list1, index=index1)
print(s)
print(type(s))


list2 = [1,2.7,np.nan,79]
s = pd.Series(data=list2)
print(s)

s = pd.Series(data = np.arange(4))
print(s)


arr1 = np.array([22.3,33.6,98,44])
s = pd.Series(data = arr1,dtype='float64')
print(s)


my_dict = {
    "name": "manahil",
    'gender': "female",
    'Role': "Consultant"
    }
s = pd.Series(data= my_dict)
print(s)
print(s.values)
print(s.dtype)
print(s.nbytes)
print(s.shape)
print(s.ndim)
print(s.size)
print(s.hasnans)


list1 = ['kiran', 'khursheed','aqsa','','sana']
index1 = ['M00','M01','M02','M03','M04']

s = pd.Series(data= list1, index=index1)
print(s)
print(type(s))


arr1 = np.random.randint(low = 100 , high = 200 , size = 5)
s.index = arr1
print(s)
print(s.index)

s.index = [2,3,4,6,5]
print(s)
print(s.index)

print(s[4])
print(s.loc[4])
# print(s.loc[0])
print(s.iloc[2])
print("!!!!!!!!!!!!")
list3 = pd.Series(s.iloc[-3:])
print(list3)
print(s.iloc[2:4])


arr  = np.random.randint(10,100,size = (6,5))
print("Numpy Array:\n",arr)

df = pd.DataFrame(data=arr)
print("panads Dataframe:\n",df)

col_labels = ['Col1','Col2','Col3','Col4','Col5']
df = pd.DataFrame(data=arr, columns=col_labels)
print(df)

row_lablels = ['Row0','Row1','Row2','Row3','Row4','Row5']
df.index = row_lablels
print(df)

print(df.head(-4))

print(df.tail(-1))

people = {
    "name" : ["manahil","ahsan","Orhan"],
    "age": [23,44,2],
    "bg": ["A-","O+","O-"],
    "cell": ["321-323","094-232","329-233"]
}
people
df = pd.DataFrame(people)
print(df)
print(df.shape)### how many rows and colomn are threre
print(df.ndim)### tell how many dimebsion are there
print(df.columns)
print(df.axes)
print(df.values)
print(df.empty)
print(df.dtypes)
print(df.info)

df_class_with_tab = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarkswithtab.csv")
print(df_class_with_tab) 
df_class_with_tab = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarkswithtab.csv", delimiter='\t',header = None)
print(df_class_with_tab.head()) 


df_class_without_collabels = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarkswithoutcollabels.csv",header=None)
print(df_class_without_collabels) 


col_names = ['roll no','gender','group','age','math','english','urdu']
df_class_without_collabels.columns = col_names
print(df_class_without_collabels.head())

df_class_with_top_comments = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarkswithtopcomments.csv" , skiprows=3)
print(df_class_with_top_comments.head(10)) 



df_class_marks = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarks.csv", nrows=5, usecols= ['rollno','group','english'])
print(df_class_marks.shape) 

sheetID = '1q_xkjkoz5_t_HhrhZWEr__bj7UzpDeVQ-kT5EUe4Ay0'
sheetName = 'Sheet1'
URL = 'https://docs.google.com/spreadsheets/d/{0}/gviz/tq?tqx=out:csv&sheet={1}'.format(sheetID, sheetName)

df = pd.read_csv(URL)
df.head()


df_class_marks = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\classmarks.csv", nrows=5, usecols= ['rollno','group','english'])
print(df_class_marks.shape) 

mask = (df_class_marks['group'] == 'group B')
print(mask.head(7))

df_class_groupB = df_class_marks.loc[df_class_marks['group']=='group B']
print(df_class_groupB)

df_groupdata = pd.read_csv(r"D:\EXD Work\lecture-0.1\git-repo\Python_Programming\Pandas\datasets\groupdata.csv")
print(df_groupdata) 

print(df_groupdata.rename(mapper= {'roll no': 'rollno','name':'fname'},axis=1,inplace=True))
print(df_groupdata.columns)
print(df_groupdata['fname'].map(len))
