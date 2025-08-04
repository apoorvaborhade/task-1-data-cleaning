import pandas as pd

df = pd.read_csv('Shopping Mall Customer Segmentation Data .csv')

print("Initial Dataset Overview:")
print(df.head())
print(df.info())

df.columns = [col.lower().replace(" ", "_") for col in df.columns]

print("\nMissing values:")
print(df.isnull().sum())
df.dropna(inplace=True)

before = df.shape[0]
df.drop_duplicates(inplace=True)
after = df.shape[0]
print(f"\nDuplicates removed: {before - after}")

df['gender'] = df['gender'].str.lower().str.strip()

df['age'] = df['age'].astype(int)
df['annual_income'] = df['annual_income'].astype(int)
df['spending_score'] = df['spending_score'].astype(int)

df.to_csv('Cleaned_Shopping_Mall_Customer_Segmentation_Data.csv', index=False)

print("\nCleaned Dataset Preview:")
print(df.head())
