from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=300, noise=0.3, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=1)
print("depth  train  test")
for depth in (1, 2, 4, 8, None):
    m = DecisionTreeClassifier(max_depth=depth, random_state=1).fit(Xtr, ytr)
    print(f"{str(depth):5}  {m.score(Xtr, ytr):.3f}  {m.score(Xte, yte):.3f}")
# low depth = high bias (underfit); big train-test gap = high variance (overfit)
