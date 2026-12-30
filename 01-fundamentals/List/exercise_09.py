# exercicio 9 - separando números 

numbers = [5, 12, 7, 29, 111, 3, 68, 90, 35, 2]
for number in numbers:
    print(number)

pares = []
impares = []

if pares == [] and impares == []:
    for number in numbers:
        if number % 2 == 0:
            pares.append(number)
        else:
            impares.append(number)
print(f'Números pares: {pares}')
print(f'Números ímpares: {impares}')

