import numpy as np
x=np.array([1,2,3,4,5])
y=np.array([20,30,40,50,60])
#multiple hypothesis to creates
h1=x
h2=2*x
h3=10*x
#finding error for all hypothesis
err1=np.mean((y-h1)**2)
err2=np.mean((y-h2)**2)
err3=np.mean((y-h3)**2)
print(err1)
print(err2)
print(err3)