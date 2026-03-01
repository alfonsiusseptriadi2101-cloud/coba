import pandas as pd

# Membaca file Excel
df = pd.read_excel("Class Exercise (2).xlsx")  # Ganti dengan nama file Anda jika berbeda

# Melihat data
print(df)
##print(df.describe())
# df.info()
print(df.columns)
print(df['Total Sales'].max())
print(df['Total Sales'].min())
print(df['Total Sales'].sum())
print(df['Total Sales'].mean())