import datetime

# Задача 1: Запрос даты рождения
day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))
year = int(input("Введите год рождения: "))

# Функция 1: определение дня недели
def get_weekday(day, month, year):
    date = datetime.date(year, month, day)
    weekdays = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return weekdays[date.weekday()]

# Функция 2: проверка високосности
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# Функция 3: расчет количества полных лет
def get_age(day, month, year):
    today = datetime.date.today()
    birth_date = datetime.date(year, month, day)
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age

# Функция 4: вывод числа в стиле "электронных табло"
def print_styled_date(day, month, year):
    # Таблица для цифр 0-9
    digits = {
        '0': [" *** ",
              "*   *",
              "*   *",
              "*   *",
              " *** "],
        '1': ["  *  ",
              " **  ",
              "  *  ",
              "  *  ",
              " *** "],
        '2': [" *** ",
              "*   *",
              "   * ",
              "  *  ",
              "*****"],
        '3': [" *** ",
              "    *",
              "  ** ",
              "    *",
              " *** "],
        '4': ["   * ",
              "  ** ",
              " * * ",
              "*****",
              "   * "],
        '5': ["*****",
              "*    ",
              "**** ",
              "    *",
              "**** "],
        '6': [" *** ",
              "*    ",
              "**** ",
              "*   *",
              " *** "],
        '7': ["*****",
              "    *",
              "   * ",
              "  *  ",
              " *   "],
        '8': [" *** ",
              "*   *",
              " *** ",
              "*   *",
              " *** "],
        '9': [" *** ",
              "*   *",
              " ****",
              "    *",
              " *** "]
    }

    date_str = f"{day:02d}.{month:02d}.{year}"
    # Разделяем на отдельные символы
    symbols = list(date_str)

    # Построение каждой линии
    for row in range(5):
        line = ""
        for sym in symbols:
            line += digits[sym][row] + "  "
        print(line)

# Основная программа
print("\nДата рождения:", day, month, year)
print("День недели:", get_weekday(day, month, year))
print("Год високосный:", "Да" if is_leap_year(year) else "Нет")
print("Возраст:", get_age(day, month, year))
print("\nДата в стиле электронных табло:")
print_styled_date(day, month, year)

