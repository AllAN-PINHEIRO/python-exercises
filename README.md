# Python: trajetória de estudos

Repositório com exercícios e projetos do meu aprendizado em Python, do básico ao desenvolvimento de APIs web. Os módulos estão numerados na ordem em que estudei, formando uma linha do tempo da evolução.

## Linha do tempo

| Módulo | Tema | O que pratiquei |
| --- | --- | --- |
| `01-fundamentos` | Fundamentos | variáveis, entrada e saída, condicionais, laços e primeiras funções |
| `02-estruturas-de-dados` | Estruturas de dados | listas, dicionários e conjuntos |
| `03-funcoes-e-modularizacao` | Funções e modularização | `*args` e `**kwargs`, escopo, recursão e separação em módulos |
| `04-poo` | Orientação a objetos | classes, herança, polimorfismo e classes abstratas |
| `05-erros-e-testes` | Erros e testes | exceções, `raise`, `assert` e `unittest` |
| `06-arquivos-e-json` | Arquivos e JSON | leitura e escrita de arquivos e persistência em JSON |
| `07-revisao-estruturas` | Revisão de estruturas | listas, conjuntos e dicionários na prática |
| `08-banco-de-dados-sqlite` | Banco de dados | SQLite com `sqlite3`: criação, CRUD, `JOIN` e agregações |
| `09-cliente-servidor-flask` | Cliente e servidor | APIs HTTP com Flask e consumo com `requests` |
| `10-tipagem-e-pydantic` | Tipagem | anotações de tipo e validação de dados com Pydantic |
| `11-apis-web-fastapi` | APIs web | FastAPI, SQLAlchemy (ORM), Pydantic e injeção de dependências |
| `projeto-final-api-flask` | Projeto | API REST com Flask, SQLite e POO |
| `projeto-biblioteca-fastapi` | Projeto | API de biblioteca com FastAPI, SQLAlchemy e pytest|

A maioria dos módulos tem uma pasta `exercicios/` com a prática guiada e uma pasta `prova/` com a avaliação daquele tema.

## Como executar

Os exemplos usam Python 3. Alguns módulos dependem de bibliotecas externas:

```
pip install flask requests fastapi uvicorn sqlalchemy pydantic
```

Cada arquivo pode ser executado de forma independente, por exemplo:

```
python 01-fundamentos/fizzbuzz.py
```

As APIs em Flask rodam com `python arquivo.py` e as APIs em FastAPI com `uvicorn arquivo:app --reload`.

## Observações

Os bancos de dados (`.db`) são criados automaticamente ao rodar os exercícios e não ficam versionados. O arquivo `gerarmd.py` gera um compilado de todo o código em `curso_completo.md`.
