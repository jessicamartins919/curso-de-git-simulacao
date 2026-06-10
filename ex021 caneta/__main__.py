from ex021 import *
def main():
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


if __name__=='__main__':
    main()