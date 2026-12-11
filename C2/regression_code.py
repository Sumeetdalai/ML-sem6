import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

x = np.array([1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957])
y = np.array([346, 411, 392, 512, 626, 640, 611, 796])
X = x[:, np.newaxis]


model = LinearRegression()
model.fit(X, y)

slope = model.coef_[0]
intercept = model.intercept_
r2 = model.score(X, y)


x_line = np.linspace(x.min(), x.max(), 100)
y_line = model.predict(x_line[:, np.newaxis])


plt.scatter(x, y, color="blue", label="Data points")
plt.plot(
    x_line,
    y_line,
    color="red",
    label=f"y = {slope:.2f}x + {intercept:.2f} (R²={r2:.2f})",
)
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()