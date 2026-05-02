import re

def normalize_phone(phone_number):
    # Використовуємо регулярний вираз, щоб видалити всі символи, крім цифр (\d) та знака плюс (+)
    # r'[^\d+]' означає: "знайти все, що НЕ (^) є цифрою (\d) або плюсом (+)"
    norm = re.sub(r'[^\d+]', '', phone_number)
    
    # Перевіряємо, як починається номер, і форматуємо його
    if norm.startswith('+38'):
        return norm
    elif norm.startswith('380'):
        return '+' + norm
    else:
        # Якщо номер починається без коду (наприклад, з '0')
        return '+38' + norm

if __name__ == "__main__":
    # Перевірка:
    raw_numbers = [
        "067\\t123 4567",
        "(095) 234-5678\\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(number) for number in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", *sanitized_numbers, sep='\n')