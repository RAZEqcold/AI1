import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# Используем URL (ссылку) для загрузки данных
url = "https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv"
df = pd.read_csv(url)

# Смотрим, какие колонки в датасете
print("--- Колонки в датасете ---")
print(df.columns.tolist())
print("\n")

print("--- Первые 5 строк датасета ---")
print(df.head())
print("\n")

print("--- Информация о типах данных ---")
print(df.info())
print("\n")

# Искусственно создаём пропуски (как в твоём исходном коде)
df.loc[0:5, 'bmi'] = np.nan
df.loc[10:15, 'smoker'] = np.nan

print("--- Количество пропущенных значений ДО заполнения ---")
print(df.isnull().sum())
print("\n")

# Заполняем пропуски:
# - bmi (числовая) -> медианой
# - smoker (категориальная) -> модой (самое частотное значение)
df['bmi'] = df['bmi'].fillna(df['bmi'].median())
df['smoker'] = df['smoker'].fillna(df['smoker'].mode()[0])

print("--- Проверка пропусков ПОСЛЕ заполнения ---")
print(df.isnull().sum())
print("\n")

# Нормализация числовых признаков
scaler = MinMaxScaler()
num_cols = ['age', 'bmi', 'children', 'charges']
df[num_cols] = scaler.fit_transform(df[num_cols])

print("--- Данные после нормализации (MinMax 0-1) ---")
print(df.head())
print("\n")

# One-Hot Encoding для категориальных переменных
# В этом датасете: sex, smoker, region
df = pd.get_dummies(df, columns=['sex', 'smoker', 'region'], drop_first=True)

print("--- ИТОГОВЫЙ ДАТАСЕТ ДЛЯ ML МОДЕЛИ ---")
print(df.head())
print("\n")
print("--- Колонки в итоге ---")
print(df.columns.tolist())