# exercicio 8 - média de notas 

# aprovado
notas = [8.0, 7.5, 9.0, 6.5]
soma = sum(notas)
media = soma / len(notas)
print(f'A média das notas é: {media:.2f}')

if media >= 7.0:
    print('Aprovado')
else: 
    print('Reprovado')

# para dar reprovado 
notas = [5.0, 7.5, 8.0, 4.5]
soma = sum(notas)
media = soma / len(notas)
print(f'A média das notas é: {media:.2f}')

if media >= 7.0:
    print('Aprovado')
else: 
    print('Reprovado')
