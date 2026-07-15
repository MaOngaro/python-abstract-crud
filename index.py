from classes.Produtos import Produtos

def menu():
    print()
    print("1 - Listar produtos")
    print("2 - Inserir produto")
    print("3 - Alterar produto")
    print("4 - Excluir produto")
    print("5 - Sair")
    print()

opcao = None

while opcao != 5:

    menu()

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite um número válido.")
        continue

    match opcao:
        case 1:
            print("********************************************************************************")
            Produtos.listar_todos()
            print("********************************************************************************")

        case 2:
            codigo = input("Digite o código: ")
            nome = input("Digite o nome: ")
            quantidade = int(input("Digite o quantidade: "))
            valor = float(input("Digite o valor: "))

            produto = Produtos(codigo, nome, quantidade, valor)
            produto.inserir()

        case 3:
            Produtos.listar_todos()
            selecionado = int(input("Qual item deseja alterar? "))
            item = Produtos.consultar(selecionado)

            if item is None:
                continue

            quantidade = int(input("Qual a nova quantidade? "))
            valor = float(input("Qual o novo valor? "))

            produto = Produtos(item['codigo'], item['nome'], quantidade, valor)
            produto.alterar(selecionado)

        case 4:
            Produtos.listar_todos()
            selecionado = int(input("Qual item deseja excluir? "))

            Produtos.excluir(selecionado)

        case 5:
            print("Saindo...")

        case _:
            print("Opção inválida.")