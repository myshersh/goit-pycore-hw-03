from datetime import datetime

def get_days_from_today(date):
    try:
        # Перетворюємо рядок з датою у об'єкт дати
        target_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        # Беремо сьогоднішню дату
        today = datetime.today().date()
        
        # Віднімаємо дати, щоб отримати різницю
        difference = today - target_date
        
        # Повертаємо тільки кількість днів
        return difference.days
        
    except ValueError:
        # Якщо ввели дату в неправильному форматі
        print("Помилка: Неправильний формат дати!")
        return None

if __name__ == "__main__":
    # Перевірка
    print("Різниця у днях:", get_days_from_today("2021-10-09"))
    print("Помилковий формат:", get_days_from_today("10-09-2021"))