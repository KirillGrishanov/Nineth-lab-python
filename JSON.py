import json
import os


DATA_FILE = "weather_data.json"  # Основний файл з даними
RESULT_FILE = "precipitation_results.json"  # Файл для результатів завдання

def load_data(filename):
    """
    Завантажує дані з JSON файлу.
    Якщо файл не існує або порожній, повертає порожній список.
    """
    if not os.path.exists(filename):
        return []  # Повертаємо порожній список, якщо файлу немає
    try:
        with open(filename, "rt", encoding="utf-8") as f:
            data = json.load(f)
            # Переконуємося, що повертаємо список (на випадок порожнього файлу)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, FileNotFoundError):
        return []  # Повертаємо порожній список у разі помилки читання

def save_data(filename, data):
    """
    Зберігає дані у JSON файл.
    """
    try:
        with open(filename, "wt", encoding="utf-8") as f:
            # indent=4 робить файл читабельним
            # ensure_ascii=False для коректного збереження кирилиці
            json.dump(data, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Помилка: Не вдалося зберегти файл {filename}. {e}")

def get_validated_input(prompt, target_type):
    """
    Універсальна функція для отримання валідованого вводу (числа).
    """
    while True:
        user_input = input(prompt)
        try:
            value = target_type(user_input)
            return value
        except ValueError:
            print(f"Помилка: Введіть коректне значення (типу {target_type.__name__}).")


def show_all_data():
    """
    1. Виведення на екран вмісту JSON файлу.
    """
    print(f"\n--- Вміст файлу '{DATA_FILE}' ---")
    data = load_data(DATA_FILE)
    if not data:
        print("Файл порожній або не існує.")
    else:
        for i, record in enumerate(data, 1):
            print(f"Запис {i}:")
            print(f"  День: {record.get('day')}")
            print(f"  Температура: {record.get('temperature')} °C")
            print(f"  Опади: {record.get('precipitation')} мм")
    print("-" * (26 + len(DATA_FILE)))

def add_record():
    """
    2. Додавання нового запису у JSON файл.
    """
    print("\n--- Додавання нового запису ---")
    
    # Завантажуємо поточні дані
    data = load_data(DATA_FILE)
    
    # Отримуємо дані від користувача
    day = get_validated_input("Введіть день місяця (1-31): ", int)
    
    # Перевірка, чи такий день вже існує
    for record in data:
        if record.get('day') == day:
            print(f"Помилка: Запис для дня {day} вже існує.")
            if input("Бажаєте оновити його? (так/ні): ").lower() != 'так':
                return # Скасовуємо додавання
            else:
                data.remove(record) # Видаляємо старий запис, щоб додати новий
                break
                
    temperature = get_validated_input("Введіть температуру (напр., 5.5 або -3): ", float)
    precipitation = get_validated_input("Введіть кількість опадів, мм (напр., 10.2): ", float)

    # Створюємо новий запис
    new_record = {
        "day": day,
        "temperature": temperature,
        "precipitation": precipitation
    }
    
    # Додаємо та зберігаємо
    data.append(new_record)
    
    # Опціонально: сортуємо дані за днем перед збереженням
    data.sort(key=lambda x: x.get('day', 0))
    
    save_data(DATA_FILE, data)
    print(f"Запис для дня {day} успішно додано (або оновлено).")

def delete_record():
    """
    3. Видалення запису з JSON файлу.
    """
    print("\n--- Видалення запису ---")
    day_to_delete = get_validated_input("Введіть день місяця для видалення: ", int)
    
    data = load_data(DATA_FILE)
    
    # Створюємо новий список, що містить всі елементи, КРІМ того, що треба видалити
    # (це найнадійніший спосіб)
    original_count = len(data)
    new_data = [record for record in data if record.get('day') != day_to_delete]
    
    if len(new_data) == original_count:
        print(f"Помилка: Запис для дня {day_to_delete} не знайдено.")
    else:
        save_data(DATA_FILE, new_data)
        print(f"Запис для дня {day_to_delete} успішно видалено.")

def search_by_day():
    """
    4. Пошук даних у JSON файлі за полем (днем).
    """
    print("\n--- Пошук запису за днем ---")
    day_to_find = get_validated_input("Введіть день місяця для пошуку: ", int)
    
    data = load_data(DATA_FILE)
    
    found = False
    for record in data:
        if record.get('day') == day_to_find:
            print("--- Знайдено запис ---")
            print(f"  День: {record.get('day')}")
            print(f"  Температура: {record.get('temperature')} °C")
            print(f"  Опади: {record.get('precipitation')} мм")
            print("-----------------------")
            found = True
            break
    
    if not found:
        print(f"Запис для дня {day_to_find} не знайдено.")

def analyze_precipitation():
    """
    5. Розв’язання завдання (дощ/сніг) та запис в інший JSON файл.
    """
    print(f"\n--- Аналіз опадів (Дощ/Сніг) ---")
    data = load_data(DATA_FILE)
    
    if not data:
        print(f"Помилка: Файл '{DATA_FILE}' порожній. Немає що аналізувати.")
        return

    total_rain = 0.0
    total_snow = 0.0
    
    
    for record in data:
        temperature = record.get('temperature', 0)
        precipitation = record.get('precipitation', 0)
        
        if temperature > 0:
            total_rain += precipitation
        else:
            total_snow += precipitation
            
    # Формуємо результат
    result_data = {
        "total_rain_mm": round(total_rain, 2),
        "total_snow_mm": round(total_snow, 2),
        "note": "Дощ - це опади при T > 0°C, сніг - при T <= 0°C."
    }
    
    # Зберігаємо результат в інший файл
    save_data(RESULT_FILE, result_data)
    
    print("Аналіз завершено!")
    print(f"Опади у вигляді дощу: {result_data['total_rain_mm']} мм")
    print(f"Опади у вигляді снігу: {result_data['total_snow_mm']} мм")
    print(f"Результат успішно збережено у файл '{RESULT_FILE}'.")


def main_menu():
    """
    Головне меню для діалогового режиму.
    """
    
    # Створимо початковий файл з даними, якщо його немає, для легкого тестування
    if not os.path.exists(DATA_FILE):
        print(f"Створюємо тестовий файл '{DATA_FILE}'...")
        initial_data = [
            {"day": 1, "temperature": 5.5, "precipitation": 10.0},
            {"day": 2, "temperature": 2.0, "precipitation": 5.0},
            {"day": 3, "temperature": -2.0, "precipitation": 15.0},
            {"day": 4, "temperature": 0.0, "precipitation": 8.0},
            {"day": 5, "temperature": 7.0, "precipitation": 0.0}
        ]
        save_data(DATA_FILE, initial_data)
    
    while True:
        print("\n" + "=" * 30)
        print("    МЕНЮ ПОГОДНОЇ СТАНЦІЇ ")
        print("=" * 30)
        print("1. Вивести всі дані про погоду")
        print("2. Додати запис про день")
        print("3. Видалити запис про день")
        print("4. Знайти запис за днем")
        print("5. Виконати завдання (Дощ/Сніг) ")
        print("6. Вийти")
        print("-" * 30)
        
        choice = input("Оберіть опцію (1-6): ")
        
        if choice == '1':
            show_all_data()
        elif choice == '2':
            add_record()
        elif choice == '3':
            delete_record()
        elif choice == '4':
            search_by_day()
        elif choice == '5':
            analyze_precipitation()
        elif choice == '6':
            print("Дякуємо за використання! До побачення.")
            break
        else:
            print("Помилка: Невірний вибір. Оберіть опцію від 1 до 6.")

if __name__ == "__main__":
    main_menu()