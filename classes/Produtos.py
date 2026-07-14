from classes.AbstractCrud import AbstractCrud

class Produtos(AbstractCrud):

    @classmethod
    def arquivo(cls):
        return 'db/produtos.json'

    def __init__ (self, codigo, nome, quantidade = 0, preco = 0):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco

    def inserir(self):
        lista = self.consultar()
        produto_duplicado = filter(lambda p: p['codigo'] == self.codigo, lista)

        if len(list(produto_duplicado)):
            print()
            print('Já existe um produto com esse código')
        else:
            super().inserir()