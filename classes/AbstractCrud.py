import json
from abc import ABC, abstractmethod

class AbstractCrud(ABC):

    @classmethod
    @abstractmethod
    def arquivo(cls):
        pass

    def details(self):
        return self.__dict__

    def inserir(self):
        lista = self.consultar()
        lista.append(self.details())
        self.__gravar_arquivo(lista)

    def alterar(self, item):
        lista = self.consultar()
        lista[item] = self.details()
        self.__gravar_arquivo(lista)

    @classmethod
    def __gravar_arquivo(cls, lista):
        with open(cls.arquivo(), 'w', encoding='utf-8') as file:
            json.dump(lista, file, indent=4, ensure_ascii=False)

        print('Operação realizada com sucesso')

    @classmethod
    def excluir(cls, item):
        lista = cls.consultar()
        try:
            del lista[item]
        except IndexError:
            print("Item não encontrado.")
            return

        cls.__gravar_arquivo(lista)

    @classmethod
    def listar_todos(cls):

        lista = cls.consultar()
        for i, p in enumerate(lista):
            print(f"{i} - {p}")

    @classmethod
    def consultar(cls, item = None):
        try:
            with open(cls.arquivo()) as file:
                lista = json.load(file)

            return lista[item] if isinstance(item, int) else lista

        except FileNotFoundError as erro:
            print("Atenção: O arquivo não foi localizado.")
            print(f"Detalhes técnicos: {erro}")
            return[]
        
        except IndexError:
            print("Item não encontrado.")
            return None