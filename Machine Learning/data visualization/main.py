import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

X = np.array([[1],[3],[4],[7],[5]])
Y = np.array([[40],[70],[75],[95],[85]])

model = LinearRegression()
model.fit(X,Y)


x_pred=np.array([[1],[2],[10],[7],[8]])
y_pred=model.predict(x_pred)

plt.scatter(x_pred,y_pred,color='red')
plt.scatter(X,Y,color='green')
plt.title("Study Hour VS Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.show()
