# Exercício 2 - Listas e funções built-in

number = [10, 40, 85, 15, 50]
print(number)
soma = sum(number)

print(f'Quantidade de elementos na lista: {len(number)}')
print(f'Soma dos números: {soma}')
print(f'O maior número: {max(number)}') # aqui não preciso usar number[3] para indicar o maior número, pois a função max() já faz isso.
print(f'O menor número: {min(number)}') 


# number[0:3] - fatiamento / slice
