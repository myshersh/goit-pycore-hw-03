import random

def get_numbers_ticket(min, max, quantity):
    # Перевіряємо, чи правильні дані нам передали
    if min < 1 or max > 1000 or min >= max or quantity < 1 or quantity > (max - min + 1):
        return []
    
    # random.sample бере унікальні числа з діапазону від min до max включно
    numbers = random.sample(range(min, max + 1), quantity)
    
    # Сортуємо список по зростанню
    numbers.sort()
    
    return numbers

if __name__ == "__main__":
    # Перевірка
    lottery_numbers = get_numbers_ticket(1, 50, 6)
    print("Ваші лотерейні числа:", lottery_numbers)