import pandas as pd
import numpy as np


input_filename = "16c67423-9d18-41f4-ba09-d660614fa3ce_Data.csv" 


output_filename = "exports_analysis_results.csv" 


series_to_find = 'Exports of goods and services (% of GDP)'

print(f"--- Починаємо обробку файлу: {input_filename} ---")


try:

    df = pd.read_csv(input_filename)
    
    print(f"Файл '{input_filename}' успішно відкрито.")

    df_exports = df[df['Series Name'] == series_to_find].copy()

    if df_exports.empty:
        print(f"ПОМИЛКА: У файлі не знайдено даних для показника: '{series_to_find}'")
    else:
        
        print(f"\n--- Перші 5 рядків для '{series_to_find}': ---")
        print(df_exports.head())
        print("--------------------------------------------------\n")

        df_exports.rename(columns={'2019 [YR2019]': 'Value_2019'}, inplace=True)
        
        df_exports['Value_2019'] = pd.to_numeric(df_exports['Value_2019'], errors='coerce')

        df_exports.dropna(subset=['Value_2019'], inplace=True)

        if df_exports.empty:
            print("ПОМИЛКА: Не знайдено коректних числових даних за 2019 рік.")
        else:
            
            max_index = df_exports['Value_2019'].idxmax()

            min_index = df_exports['Value_2019'].idxmin()

            max_data = df_exports.loc[max_index]
            min_data = df_exports.loc[min_index]

            print("--- РЕЗУЛЬТАТИ ПОШУКУ (2019) ---")
            print(f"Показник: {series_to_find}")
            print(f"\nНайвище значення:")
            print(f"   Країна: {max_data['Country Name']}")
            print(f"   Значення: {max_data['Value_2019']}%")
            print(f"\nНайнижче значення:")
            print(f"   Країна: {min_data['Country Name']}")
            print(f"   Значення: {min_data['Value_2019']}%")
            print("--------------------------------------------------\n")

            results_df = pd.DataFrame({
                'Показник': ['Найнижчий', 'Найвищий'],
                'Країна': [min_data['Country Name'], max_data['Country Name']],
                'Значення (% ВВП за 2019)': [min_data['Value_2019'], max_data['Value_2019']]
            })

            results_df.to_csv(output_filename, index=False, encoding='utf-8')
            
            print(f"Результати пошуку успішно збережено у файл '{output_filename}'")


except FileNotFoundError:
    print(f"!!! ПОМИЛКА: ФАЙЛ НЕ ЗНАЙДЕНО !!!")
    print(f"Переконайтеся, що файл '{input_filename}' знаходиться у тій самій папці, що і скрипт.")

except pd.errors.EmptyDataError:
    print(f"!!! ПОМИЛKA: Файл '{input_filename}' порожній або має невірний формат.")

except PermissionError:
    print(f"!!! ПОМИЛКА: Немає доступу (прав) для читання '{input_filename}' або запису у '{output_filename}'.")

except Exception as e:
    print(f"!!! Виникла непередбачена помилка: {e}")