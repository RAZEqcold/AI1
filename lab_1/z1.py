import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

csv_file = "smoking_health_data_final.csv"
url = "https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv"
df = pd.read_csv(csv_file)

df.loc[0:5, 'bmi'] = np.nan
df.loc[10:15, 'smoker'] = np.nan


print("--- Первые 5 строк реального датасета ---")
print(df.head())
print("\n")


print("--- Количество пропущенных значений ДО заполнения ---")
print(df.isnull().sum())
print("\n")


df['bmi'] = df['bmi'].fillna(df['bmi'].median())


df['smoker'] = df['smoker'].fillna(df['smoker'].mode()[0])

print("--- Проверка пропусков ПОСЛЕ заполнения ---")
print(df.isnull().sum())
print("\n")

scaler = MinMaxScaler()
num_cols = ['age', 'bmi', 'children', 'charges']
df[num_cols] = scaler.fit_transform(df[num_cols])

print("--- Данные после нормализации (MinMax 0-1) ---")
print(df.head())
print("\n")

df = pd.get_dummies(df, columns=['sex', 'smoker', 'region'], drop_first=True)

print("--- Итоговый вид датасета для ML модели ---")
print(df.head())

