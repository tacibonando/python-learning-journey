# exercicio 7 - lista de usuários

users = ['Ana', 'Lucas', 'João', 'Larissa', 'Cristina']

user = input('Digite seu nome: ') 
if user in users:
    print('Usuário encontrado!')
else: 
    print('Usuário não encontrado!')


# erro ocorrido - digitei as duas variáveis 'users' e 'user' com input iguais (ambos escritos 'users') e deu erro na leitura do input, pois o python não conseguiu diferenciar as duas variáveis, dando "usuário encontrado" mesmo digitando um nome que não estava na lista. Para resolver isso, alterei o nome da variável do input para 'user' e o erro foi resolvido. 
