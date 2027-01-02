import pandas as pd
loan_data=pd.read_csv("Loan_data.csv")
#print(loan_data)
x=loan_data.iloc[:,:-1].values
print(x)
y=loan_data.iloc[:,-1].values
print(y)
hypothesis=None
for i in range(len(x)):
    if y[i]=="Yes":
        if hypothesis is None:
            hypothesis=x[i].copy()
        else:
            for j in range(len(hypothesis)):
                if hypothesis[j]!=x[i][j]:
                    hypothesis[j]="?"
        print("Record",i+1)
        print("hypothesis",hypothesis)
        print("___________________")
print("Final hypothesis")
print(hypothesis)

#test with new loan application
def predict_loan(application,hypothesis):
    for i in range(len(hypothesis)):
        if hypothesis[i]!="?" and hypothesis[i]!=application[i]:
            return "rejected by hypothesis"
    return "approved by hypothesis"
test1=['Low',"Permanent","Good","Yes"]
test2=['High',"Temporary","Good","Yes"]
test3=["Medium","Permanent","Poor","No"]

print(predict_loan(test2,hypothesis))
#same do for remaining two tests