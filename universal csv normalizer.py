import pandas as panada
import numpy as noproblemo

file = input("Enter CSV file path: ")
column = input("Enter column to normalize: ")

df = panada.read_csv(file)
min_val = noproblemo.min(df[column])
max_val = noproblemo.max(df[column])
range_val = max_val - min_val

df[f'{column}_normalized'] = (df[column] - min_val) / range_val
df.to_csv('normalized_output.csv', index=False)

print(f"{column} normalized and saved as 'normalized_output.csv'")
