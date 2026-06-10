from rich import print
class Caneta:
    def __init__(self, cor = ''):
        self.cor = cor.lower()
        self.tampada = True

    def destampar(self):
        self.tampada = False

    def escrever(self, escrita = ''):
        if self.tampada:
            if self.cor == 'azul':
                print('A [blue]caneta[/] está tampada!')

            if self.cor == 'vermelha':
                print('A [red]caneta[/] está tampada!')

            if self.cor == 'verde':
                print('A [green]caneta[/] está tampada!')
        else:        
            if self.cor == 'azul':
                print(f'[blue]{escrita}[/]', end='')

            if self.cor == 'vermelha':
                print(f'[red]{escrita}[/]', end='')

            if self.cor == 'verde':
                print(f'[green]{escrita}[/]',end='')
        
    def quebrar_linha(self, espaco = 0):
        for l in range(1, espaco):
            print('\n')


c1 = Caneta('azul')
c2 = Caneta('vermelha')
c3 = Caneta('verde')


c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever('haai')
c1.quebrar_linha(2)
c2.escrever('houhouhou ')
c3.escrever('xexelento')

