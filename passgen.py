import random

while True:
    simvols = ['f', 'd', 's', '4', '3', '2', 'm', 'e', '$']
    try:
        nums = int(input('Введи количество символов в пароле: '))
        if nums < 4:
            print('Пароль не может быть меньше 4 символов')
            continue
        
        def generation():
            password = ''
            for i in range(nums):
                password += random.choice(simvols)
            return password
        
        print(f'Сгенерированный пароль: {generation()}')
        break
        
    except ValueError:
        print('Вводите число!')