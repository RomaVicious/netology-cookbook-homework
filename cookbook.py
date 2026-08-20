def parse_recipes(file_name):
    """Прочитать файл рецептов и вернуть словарь cook_book."""
    cook_book = {}
    with open(file_name, encoding='utf-8') as file:
        lines = [line.strip('\n') for line in file]

    position = 0
    total_lines = len(lines)
    while position < total_lines:
        if lines[position].strip() == '':
            position += 1
            continue

        dish_name = lines[position].strip()
        position += 1
        ingredient_count = int(lines[position].strip())
        position += 1

        ingredients = []
        for _ in range(ingredient_count):
            name, quantity, measure = (
                part.strip() for part in lines[position].split('|')
            )
            ingredients.append({
                'ingredient_name': name,
                'quantity': int(quantity),
                'measure': measure,
            })
            position += 1

        cook_book[dish_name] = ingredients

    return cook_book


def get_shop_list_by_dishes(cook_book, dishes, person_count):
    """Посчитать список покупок для набора блюд на person_count персон."""
    shop_list = {}
    for dish in dishes:
        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': ingredient['measure'],
                    'quantity': quantity,
                }

    return shop_list


def merge_files(file_names, output_name):
    """Объединить файлы в один: от меньшего к большему числу строк,
    перед содержимым каждого файла — его имя и количество строк."""
    files_info = []
    for name in file_names:
        with open(name, encoding='utf-8') as file:
            lines = file.readlines()
        files_info.append((name, lines))

    files_info.sort(key=lambda item: len(item[1]))

    with open(output_name, 'w', encoding='utf-8') as output_file:
        for name, lines in files_info:
            output_file.write(f'{name}\n')
            output_file.write(f'{len(lines)}\n')
            output_file.writelines(lines)
            if lines and not lines[-1].endswith('\n'):
                output_file.write('\n')


if __name__ == '__main__':
    cook_book = parse_recipes('recipes.txt')
    print('Задача 1. Словарь cook_book:')
    for dish_name, ingredients in cook_book.items():
        print(dish_name, '->', ingredients)

    print()
    print('Задача 2. Список покупок на 3 персоны для Омлет и Фахитос:')
    shop_list = get_shop_list_by_dishes(
        cook_book, ['Омлет', 'Фахитос'], 3
    )
    for ingredient_name, info in shop_list.items():
        print(ingredient_name, '->', info)

    print()
    print('Задача 3. Объединение файлов в result.txt')
    merge_files(
        ['exercise3/1.txt', 'exercise3/2.txt', 'exercise3/3.txt'],
        'result.txt',
    )
    print('Готово, см. result.txt')
