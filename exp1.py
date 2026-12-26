import pandas as pd
data={
"rollno":[101,102,103,104,105],
"name":["a","b","c","d","e"],
"dept":["CSE","AIML","AIML","IT","CSE"],
"mark":[60,60,34,38,90],
"status":["Pass","Pass","Fail","Pass","Fail"]
}

df=pd.DataFrame(data)
print(df)
#for printing sample records (first five)
print(df.head(3))
print(df.tail(3))
# it will print matrix shape of database
print(df.shape)
#it will print datatypes of each col
print(df.dtypes)
#converting dict into list
arr=df.columns.tolist()
print(arr)
#filter by column
print(df[['rollno','mark']])

#to add new column after creating dataframe
df["DOB"]=pd.to_datetime(["2001-11-01","2002-10-16","2001-08-07",
            "2001-10-25","2002-12-18"])
print(df)

#filter by row by condition
print(df[df["dept"]=="AIML"])
print(df[df["mark"]>=61])

#split year from entire date


df["birthyear"]=df["DOB"].dt.year
print(df)
