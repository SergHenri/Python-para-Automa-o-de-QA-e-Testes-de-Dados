#---------------------------
numero = int(input('Digite um numero: '))
if numero % 2 == 0:
      print('O numero é par')   
else:
      print('O numero é impar')
      
#---------------------------
idade = int(input('Digite sua idade: '))
if idade >= 0 and idade <= 12:
    print('Criança')
elif idade > 12 and idade <= 18:
    print('Adolescente')
elif idade > 18 and idade <= 60:
    print('Adulto')
else:
    print('Idoso')  
    
#---------------------------
usuario = str(input('Digite seu nome de usuario: '))
senha = int(input('Digite sua senha: '))

if usuario == "ser" and senha == 8528:
    print('Acesso permitido')
else:
    print('Acesso negado')
    
#---------------------------

x = float(input('Digite um numero X da cordenada X: '))
y = float(input('Digite um numero Y da cordenada Y: '))

if x > 0 and y > 0:
    print('Primeiro quadrante')
elif x < 0 and y > 0:
    print('Segundo quadrante')
elif x < 0 and y < 0:
    print('Terceiro quadrante')
elif x > 0 and y < 0:
    print('Quarto quadrante')
else:
    print('Origem')



















