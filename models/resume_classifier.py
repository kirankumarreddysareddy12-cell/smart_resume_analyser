from sklearn.neighbors import KNeighborsClassifier
import numpy as np

X = np.array([[5],[10],[15],[20]])
y = ["Beginner", "Junior", "Mid", "Senior"]

model = KNeighborsClassifier(n_neighbors=1)
model.fit(X, y)

def predict_level(skill_count):
    return model.predict([[skill_count]])[0]
