# Numpy

# import numpy as np
# numpy array
# 0 dimension
# a=np.array(50)
# print(a)
# print(f" Zero dimension : {a.ndim}")

# 1D array
# data=[10,20,30,40,50]
# one_d_array=np.array(data)
# print(one_d_array)
# print(f'ond D Array Dimension:{one_d_array.ndim}')
# print(f'shape of the Array :{one_d_array.shape}')
# print(f'Size of the Array:{one_d_array.size}')

# 2D Array
# data=[
#     [10,20,30,40],
#     [40,50,60,70]
# ]
# two_d_array=np.array(data)
# print(two_d_array)
# print(f'two D Array Dimension:{two_d_array.ndim}')
# print(f'shape of the Array :{two_d_array.shape}')
# print(f'Size of the Array:{two_d_array.size}')

#3D Array
# data=[
#     [
#         [10,20,30],
#         [40,50,60]
#     ],
#     [
#         [70,80,90],
#         [100,110,120]
#     ]
# ]
# three_d_array=np.array(data)
# print(three_d_array)
# print(f'three D Array Dimension:{three_d_array.ndim}')
# print(f'shape of the Array :{three_d_array.shape}')
# print(f'Size of the Array:{three_d_array.size}')

# Reshaping of the array
# data=[
#     [10,20,30,40],
#     [40,50,60,70]
# ]
# two_d_array=np.array(data)
# print(two_d_array.reshape(4,2))

# pandas

import pandas as pd
df=pd.read_csv("dataset_2.csv")
# print(df)
# print first 10 records
# print(df.head(10))
# print last 10 records
# print(df.tail(10))

#Specific Columns
# print(df[['Area_SqFt','Rooms','Price']])

# Describe or summary of data frame
# print(df.describe())

# location
# print(df.groupby('Location')['Location'].count())

# print(df.groupby('Furnishing').count())

# print(df.groupby('Property_Type')['Property_Type'].count())
# print(df.groupby('Property_Type')['Area_SqFt'].mean())
# print(df.groupby('Property_Type')[['Area_SqFt','Rooms','Build_Year']].mean())

#Chech how many null values are there
# print(df.isna().sum())

# remove null values
df.dropna(inplace=True)
# # print(df) 
# print(df.isna().sum())

df.drop_duplicates(inplace=True)
print(df)

# print("===============================================")

# import matplotlib.pyplot as plt
# df.plot(kind='scatter',x='Area_SqFt',y='Price')
# plt.show()

# print("===============================================")

# factorization

# before text

# df_copy=df.copy()
# df['original_label_location']=df_copy['Location']
# df['original_label_street_type']=df_copy['Street_Type']
# df['original_label_has_pool']=df_copy['Has_Pool']
# df['original_label_property_type']=df_copy['Property_Type']
# df['original_furnishing']=df_copy['Furnishing']


# After Factorization

# print(df['Location'])
# print(df[['original_label_location','Location']].head(10))
# print("===============================================")
df['Location']=pd.factorize(df['Location'])[0]
df['Street_Type']=pd.factorize(df['Street_Type'])[0]
df['Has_Pool']=pd.factorize(df['Has_Pool'])[0]
# # print(df)
df['Property_Type']=pd.factorize(df['Property_Type'])[0]
df['Furnishing']=pd.factorize(df['Furnishing'])[0]
# # print(df)
# # df['Property_Type']=pd.factorize(df['Property_Type'])[0]
# df[['original_label_location','Location']]

# # Numeric labels for location
# print(df.groupby(['original_label_location','Location',])['Location'].count())
# print(df.groupby(['original_label_street_type','Street_Type',])['Street_Type'].count())
# print(df.groupby(['original_label_has_pool','Has_Pool',])['Has_Pool'].count())
# print(df.groupby(['original_label_property_type','Property_Type',])['Property_Type'].count())
# print(df.groupby(['original_furnishing','Furnishing'])['Furnishing'].count())

# print(df)

from sklearn .linear_model import LinearRegression
X=df[['Area_SqFt','Rooms','Build_Year','Location','Street_Type','Furnishing','Property_Type','Has_Pool']]
y=df['Price']
model=LinearRegression()
model.fit(X,y)

# TEST DATA

Area_SqFt=4316.818615
Rooms=6
Build_Year=2008
Location=0
Street_type=2
Furnishing=0
Property_Type=0
Has_Pool=0

test_data=[[Area_SqFt,Rooms,Build_Year,Location,Street_type,Furnishing,Property_Type,Has_Pool]]
result=model.predict(test_data)
print(result)






