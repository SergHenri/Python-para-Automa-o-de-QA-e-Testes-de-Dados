'''1.Atribua o valor 'Italiana' ao atributo categoria da instância restaurante_praca da classe Restaurante.
'''
class Restaurante:
    nome = ''
    categoria = ''
    ativo = bool()
    
    
restaurante_praca = Restaurante()
restaurante_praca.nome = 'Restaurante da Italius'
restaurante_praca.categoria = 'Italiana'
restaurante_praca.ativo = True

print(vars(restaurante_praca))

'''2.Acesse o valor do atributo nome da instância restaurante_praca da classe Restaurante.
'''
print(vars(restaurante_praca)['nome'])

'''3.Verifique o valor inicial do atributo ativo para a instância restaurante_praca e exiba uma mensagem informando se o restaurante está ativo ou inativo.'''

print(f'O {restaurante_praca.nome} está {"ativo" if restaurante_praca.ativo else "inativo"}.')

'''4.Acesse o valor do atributo de classe categoria diretamente da classe Restaurante e armazene em uma variável chamada categoria.
'''

categoria = restaurante_praca.categoria
print(categoria)

'''5.Altere o valor do atributo nome para 'Bistrô'.
'''

restaurante_praca.nome = 'Bistro'
print(vars(restaurante_praca))

''''6.Crie uma nova instância da classe Restaurante chamada restaurante_pizza com o nome 'Pizza Place' e categoria 'Fast Food'.
'''

restaurante_pizza = Restaurante()
restaurante_pizza.nome = 'Pizza Place'
restaurante_pizza.categoria = 'Fast Food'
restaurante_pizza.ativo = False
print(vars(restaurante_pizza))

'''7.Verifique se a categoria da instância restaurante_pizza é 'Fast Food'.
'''

print(f'{"A categoria do restaurante é Fast Food" if restaurante_pizza.categoria == "Fast Food" else "A categoria do restaurante é diferente de Fast Food"}.')

'''8.Mude o estado da instância restaurante_pizza para ativo.
'''
restaurante_pizza.ativo = True
print(vars(restaurante_pizza))
print(f'O {restaurante_pizza.nome} está {"ativo" if restaurante_pizza.ativo else "inativo"}.')

'''9.Imprima no console o nome e a categoria da instância restaurante_praca.'''

print(f"Nome do restaurante: {restaurante_praca.nome}\nCategoria: {restaurante_praca.categoria}\nAtivo: {'Sim' if restaurante_praca.ativo else 'Não'}")

