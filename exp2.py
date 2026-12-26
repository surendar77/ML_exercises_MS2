import pandas as pd
import numpy as np

#read csv file
df=pd.read_csv("data.csv")
print(df)
#hanling missing values
print(df.isnull())
print(df.isnull().sum())
#remove the entire row of missing value
# df.dropna(inplace=True)
# print(df)
#replace with constant value
# df["dept"]=df["dept"].fillna("NA")
# print(df)
#replace with mean,median or mode
df["dept"]=df["dept"].fillna(df["dept"].mode()[0])
print(df)
#finding duplicate values or rows
print(df.duplicated())
#used to count the duplicate values
print(df.duplicated().sum())
#remove duplicated
df.drop_duplicates(inplace=True)
print(df)
print(df[df["age"]>100])
df.loc[df["age"]>100,"age"]=np.nan
print(df)
#create missing values with mean
df["age"]=df["age"].fillna(df["age"].mean())
print(df)
df.to_csv("clean_data.csv",index=false)

