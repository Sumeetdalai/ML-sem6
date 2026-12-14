import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

x1 = np.array([0, 1, 0, 1])
x2 = np.array([0, 0, 1, 1])
y = np.array([1, 3, 4, 7])

X = np.column_stack((x1, x2))

model = LinearRegression()
model.fit(X, y)

ypred = model.predict(X)

ax = plt.figure().add_subplot(111, projection="3d")

ax.scatter(x1, x2, y, color="green")
ax.plot_trisurf(x1, x2, ypred, alpha=0.5)

ax.set_xlabel("X1")
ax.set_ylabel("X2")
ax.set_zlabel("Y")

plt.show()


