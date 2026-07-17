import pandas as pd
data = {
    "Name" : ["John","Anu","Smith"],
    "Age" : [25,36,32],
    "City" : ["Kottayam" ,"Ernakulam", "Kollam"]
}

df = pd.DataFrame(data)
print(df)
print("\nData Frame Information")
print(df.info())