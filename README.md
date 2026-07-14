# Python Abstract CRUD

Projeto de estudo desenvolvido a partir das aulas de **Programação Orientada a Objetos em Python**, com foco em classes abstratas (`ABC`), herança e o uso combinado de métodos de instância e `classmethod`.

O sistema é um CRUD simples de produtos, via linha de comando, com persistência de dados em arquivo JSON.

## Conceitos praticados

- Classes abstratas (`ABC`) e métodos abstratos (`@abstractmethod`)
- Herança e reuso de código via `super()`
- Diferença entre métodos de instância e `@classmethod`
- Encapsulamento com atributos/métodos privados (`__`)
- Persistência de dados em arquivo JSON
- Tratamento de exceções (`try/except`)
- `match/case` para menu interativo

## Estrutura do projeto

```
.
├── classes/
│   ├── AbstractCrud.py   # Classe abstrata com a lógica genérica de CRUD
│   └── Produtos.py       # Implementação concreta para produtos
├── db/
│   └── produtos.json     # Arquivo de persistência (criado automaticamente)
├── index.py               # Menu interativo (ponto de entrada)
└── README.md
```

## Como funciona

`AbstractCrud` centraliza as operações de **inserir**, **alterar**, **excluir**, **consultar** e **listar**, além de definir o contrato obrigatório `arquivo()`, que cada subclasse precisa implementar informando onde seus dados serão salvos.

`Produtos` estende `AbstractCrud`, define o caminho do arquivo (`db/produtos.json`) e adiciona uma regra de negócio própria: impedir a inserção de produtos com código duplicado.

## Como executar

Pré-requisito: Python 3.10+ (por causa do `match/case`).

```bash
python index.py
```

O menu apresenta as opções:

```
1 - Listar produtos
2 - Inserir produto
3 - Alterar produto
4 - Excluir produto
5 - Sair
```

Os dados são salvos automaticamente em `db/produtos.json` a cada operação.

## Exemplo de dado salvo

```json
[
    {
        "codigo": "001",
        "nome": "Teclado",
        "quantidade": 10,
        "preco": 99.9
    }
]
```

## Possíveis evoluções futuras

- Validação mais robusta de entradas (índices fora do intervalo, tipos inválidos)
- Testes automatizados
- Outras entidades reutilizando `AbstractCrud` (ex: Clientes, Fornecedores)

---

Projeto desenvolvido para fins de aprendizado de Programação Orientada a Objetos em Python.
