# exercicio 6 - lista de compras

compras = ['Arroz', 'Batata', 'Feijão', 'Macarrão', 'Frango']
print(compras)

compras.append('Carne') 
compras.append('Alface')
compras.remove('Macarrão')
print(f'Lista de compras atualizada: {compras}')

total_itens = len(compras)
print(f"Total de itens na lista: {total_itens}")

compras.sort()
print(f'Lista de compras ordenada: {compras}')
