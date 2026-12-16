import numpy as np
import matplotlib.pyplot as plt

X=np.array([1,2,3,4])
Y=np.array([3,4,6,7])

m=0
c=0
lr=0.01
n=len(X)

plt.scatter(X,Y,label="Actual Data")

for i in range(1000):
    Y_pred=m*X+c
    dm=(-2/n)*sum(X*(Y-Y_pred))
    dc=(-2/n)*sum(Y-Y_pred)
    m=m-lr*dm
    c=c-lr*dc

    if i in [0,1,2,4,9,19,49,99,499,999]:
        plt.plot(X,m*X+c,label="Iteration "+str(i+1))

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Gradient Descent - Different Regression Lines")
plt.legend()
plt.show()