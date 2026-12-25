import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 30, 45], "salary": [15000, 30000, 50000, 90000]})
print(df)
for scaler in (MinMaxScaler(), StandardScaler()):
    print("\n" + type(scaler).__name__)
    print(pd.DataFrame(scaler.fit_transform(df), columns=df.columns).round(3))
