from sklearn.naive_bayes import GaussianNB

# [study hours, sleep hours] -> 1 pass, 0 fail
X = [[1, 4], [2, 5], [3, 5], [6, 7], [7, 6], [8, 8]]
y = [0, 0, 0, 1, 1, 1]
model = GaussianNB().fit(X, y)
sample = [[5, 6]]
print("Prediction:", model.predict(sample)[0])
print("Probabilities [fail, pass]:", model.predict_proba(sample)[0].round(4))
