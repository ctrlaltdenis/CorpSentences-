def get_existing_proverbs(filename):
    """Возвращает множество существующих пословиц из файла"""
    existing = set()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                # Извлекаем пословицу (часть до первого символа '|')
                proverb = line.split('|')[0].strip()
                existing.add(proverb.lower())  # Для сравнения в нижнем регистре
    except FileNotFoundError:
        pass  # Файл еще не создан - возвращаем пустое множество
    return existing

def finnish_sentence():
    fin_file = "fin.txt"
    existing = get_existing_proverbs(fin_file)
    
    with open(fin_file, "a", encoding="utf-8") as f1:
        while True:
            x = input('Введите пословицу на финском языке: ').strip()
            if not x:
                print("Пословица не может быть пустой!")
                continue
                
            # Форматирование пословицы
            if not x.endswith('.'):
                x += '.'
            formatted_x = x[0].upper() + x[1:]
            
            # Проверка на дубликат
            if formatted_x.lower() in existing:
                print("Эта пословица уже есть в корпусе! Введите другую.")
                continue
                
            w = input('Введите тематику (через пробел): ').strip()
            if not w:
                print("Тематика не может быть пустой!")
                continue
                
            # Обработка тегов
            tags = [f"|t:{tag.upper()}" for tag in w.split()]
            tags_str = ' '.join(tags)
            
            # Запись в файл
            f1.write(f"{formatted_x}{tags_str}\n")
            print("Пословица успешно добавлена!")
            break

def russian_sentence():
    rus_file = "rus.txt"
    existing = get_existing_proverbs(rus_file)
    
    with open(rus_file, "a", encoding="utf-8") as r1:
        while True:
            z = input('Введите пословицу на русском языке: ').strip()
            if not z:
                print("Пословица не может быть пустой!")
                continue
                
            # Форматирование пословицы
            if not z.endswith('.'):
                z += '.'
            formatted_z = z[0].upper() + z[1:]
            
            # Проверка на дубликат
            if formatted_z.lower() in existing:
                print("Эта пословица уже есть в корпусе! Введите другую.")
                continue
                
            w = input('Введите тематику (через пробел): ').strip()
            if not w:
                print("Тематика не может быть пустой!")
                continue
                
            # Обработка тегов
            tags = [f"|t:{tag.upper()}" for tag in w.split()]
            tags_str = ' '.join(tags)
            
            # Запись в файл
            r1.write(f"{formatted_z}{tags_str}\n")
            print("Пословица успешно добавлена!")
            break

# Основной цикл программы
while True:
    print("\n1. Добавить финскую пословицу")
    print("2. Добавить русскую пословицу")
    print("3. Выйти")
    choice = input("Выберите действие: ").strip()
    
    if choice == '1':
        finnish_sentence()
    elif choice == '2':
        russian_sentence()
    elif choice == '3':
        print("Работа завершена")
        break
    else:
        print("Некорректный ввод, попробуйте снова")