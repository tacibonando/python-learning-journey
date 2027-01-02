# exercise 03 - average calculator
# calculate the average of three grades and determine if the student passed or failed

math = 8.5
portuguese = 7.0
english = 9.0

average = (math + portuguese + english) / 3
print(f'a média das notas é: {average:.2f}')

if average >= 7:
    print('o aluno foi aprovado!')
else:
    print('o aluno não foi aprovado.')


# anotações - no enunciado não pedia if/else mas para praticar, fiz a verificação de aprovação do aluno.
