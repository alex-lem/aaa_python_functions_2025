def hello_world(name: str, age: int, border: str = '!'):
    return f'{border}Hello, world. My name is {name}, my age is {age}{border}'


# Передаем позиционные аргументы
hello_world('Alexey', 29, '!!!')
hello_world(29, 'Alexey', '!!!')

# Передаем именнованные аргументы
hello_world(age=29, name='Alexey', border='!!!')

# Комбинация
hello_world('Alexey', age=29, border='?')

# Опускаем дефолтный(опциональный аргумент)
hello_world('Alexey', age=29)
hello_world('Alexey', 29)

