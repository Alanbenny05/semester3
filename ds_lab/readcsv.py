import pandas as pd
df = pd.read_csv("test.csv")
print("First row : ")
print(df.head(1))
print("First column : ")
print(df.tail(1))