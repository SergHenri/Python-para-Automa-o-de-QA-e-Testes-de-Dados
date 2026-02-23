from codigo.bytebank import Funcionario
import pytest
from pytest import mark



class TestClass:
    def test_quando_idade_recebe_13_03_2000_deve_retornar_22(self):
        #Given - Dado que tenho um funcionário com data de nascimento 13/03/2000
        entrada = '13/03/2000'
        funcionario_teste = Funcionario('Teste', entrada, 10000)
            
        
        #When - Quando eu calcular a idade do funcionário
        resultado = funcionario_teste.idade()
        
        
        #Then - Então a idade deve ser 22 anos
        esperado = 26
        assert resultado == esperado

    def test_quando_sobrenome_recebe_Lucas_Carvalho_deve_retornar_Carvalho(self):
        #Given - Dado que tenho um funcionário com nome completo Lucas Carvalho
        entrada = 'Lucas Carvalho'
        funcionario_teste = Funcionario(entrada, '13/03/2000', 10000)
            
        
        #When - Quando eu calcular o sobrenome do funcionário
        resultado = funcionario_teste.sobrenome()
        
        
        #Then - Então o sobrenome deve ser Carvalho
        esperado = 'Carvalho'
        assert resultado == esperado
        
    #CRIANDO TESTE ANTES DO CODIGO    
    def test_decrescimo_salario_quando_recebe_100000_de_retornar_90000(self):
        #Given - Dado que tenho um funcionário com salário de 100000
        entrada_salario = 100000
        entrada_nome = 'Paulo Bragança'
        funcionario_teste = Funcionario(entrada_nome, '13/03/2000', entrada_salario)
            
        
        #When - Quando eu calcular o decrescimo do salário do funcionário
        funcionario_teste.decrescimo_salario()
        resultado = funcionario_teste.salario
        
        
        #Then - Então o salário deve ser 90000
        esperado = 90000
        assert resultado == esperado

    @mark.calcular_bonus
    def test_quando_calcular_bonus_recebe_1000_deve_retornar_100(self):
        #Given - Dado que tenho um funcionário
        entrada = 1000

        

        #When - Quando eu calcular o decrescimo do salário do funcionário
        funcinario_teste = Funcionario('Teste', '13/03/2000', entrada)
        resultado = funcinario_teste.calcular_bonus()
        


        #Then - Então a saida será
        esperado = 100 
        assert resultado == esperado
    
    @mark.calcular_bonus
    def test_para_quando_calcular_bonus_recebe_valor_acima_de_1000_deve_retornar_exception(self):
        #Given - Dado que tenho um funcionário
        entrada = 2000
        funcinario_teste = Funcionario('Teste', '13/03/2000', entrada)
        
        #When - Quando eu calcular o decrescimo do salário do funcionário
        with pytest.raises(Exception):
            resultado = funcinario_teste.calcular_bonus()
        #Then - Então a saida será 
           
    

        




