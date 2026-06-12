from rich import print
class Pessoa:
    def __init__(self, nome, idade):
        self.nome=nome
        self.idade=idade
    
    def apresentar(self):
        print(f'Olá, meu nome é [purple]{self.nome}[/] e tenho [green]{self.idade}[/]')

p1 = Pessoa('janulsa', 32)
p1.apresentar()