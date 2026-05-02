from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    # Визначаємо поточну дату системи
    today = datetime.today().date()
    
    # Список для збереження результатів
    upcoming_birthdays = []

    for user in users:
        # Перетворюємо рядок з датою народження у об'єкт дати
        birthday_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        try:
            # Спочатку встановлюємо рік дня народження на поточний рік
            birthday_this_year = birthday_date.replace(year=today.year)
        except ValueError:
            # Обробка випадку, коли людина народилася 29 лютого, а поточний рік не високосний
            # Переносимо день народження на 1 березня
            birthday_this_year = birthday_date.replace(year=today.year, month=3, day=1)

        # Якщо день народження в цьому році вже минув, розглядаємо наступний рік
        if birthday_this_year < today:
            try:
                birthday_this_year = birthday_date.replace(year=today.year + 1)
            except ValueError:
                birthday_this_year = birthday_date.replace(year=today.year + 1, month=3, day=1)

        # Визначаємо різницю у днях між днем народження та сьогоднішнім днем
        delta_days = (birthday_this_year - today).days

        # Перевіряємо, чи день народження відбудеться протягом наступних 7 днів (від 0 до 6 днів включно)
        if 0 <= delta_days <= 6:
            # Перевіряємо, чи день народження припадає на вихідний
            # weekday() повертає 0 для понеділка і 6 для неділі
            if birthday_this_year.weekday() == 5: # Субота
                # Переносимо на понеділок (додаємо 2 дні)
                congrat_date = birthday_this_year + timedelta(days=2)
            elif birthday_this_year.weekday() == 6: # Неділя
                # Переносимо на понеділок (додаємо 1 день)
                congrat_date = birthday_this_year + timedelta(days=1)
            else:
                # Якщо це не вихідний день, залишаємо дату без змін
                congrat_date = birthday_this_year

            # Додаємо словник з ім'ям та датою привітання у фінальний список
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congrat_date.strftime("%Y.%m.%d")
            })

    # Повертаємо список усіх привітань на наступний тиждень
    return upcoming_birthdays

if __name__ == "__main__":
    # Перевірка
    users = [
        {"name": "John Doe", "birthday": "1985.04.5"}, # ДН припадає на день в мнулому
        {"name": "Jane Smith", "birthday": "1992.02.29"}, # Перевірка що високосний рік обробляється валідно
        {"name": "Mike Smith", "birthday": "1992.05.03"}, # ДН припадає на неділю
        {"name": "Oleg Smith", "birthday": "1992.05.02"}, # ДН припадає на суботу
        {"name": "Nina Smith", "birthday": "1992.05.07"} # ДН припадає на робочий день на цьому тижні
    ]

    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming_birthdays)