from classes.AbstractCrud import AbstractCrud

class Produtos(AbstractCrud):

    arquivo = 'db/produtos.json'

    def __init__ (self, codigo, nome, quantidade = 0, preco = 0):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco

    def inserir(self):
        lista = self.consultar()
        produtoDuplicado = filter(lambda p: p['codigo'] == self.codigo, lista)

        if len(list(produtoDuplicado)):
            print()
            print('Já existe um produto com esse código')
        else:
            super().inserir()