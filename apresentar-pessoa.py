from rich import print
from random import choice
class Pessoa:
    def __init__(self, nome, idade):
        self.nome=nome
        self.idade=idade
        self.habilidade=['mão flexivel', 'comer sem mastigar', 'malabarismo', 'magica']
    
    def apresentar(self):
        print(f'Olá, meu nome é [purple]{self.nome}[/] e tenho [green]{self.idade}[/], minha habilidade é {choice(self.habilidade)}')

p1 = Pessoa('janulsa', 32)
p1.apresentar()