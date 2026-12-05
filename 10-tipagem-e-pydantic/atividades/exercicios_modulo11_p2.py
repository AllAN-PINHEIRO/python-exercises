"""
Módulo 11 — Tipagem Estática, Pydantic v2 e FastAPI
Arquivo de Exercícios Práticos (#4 e #5)

Instruções:
- Abra este arquivo no seu VS Code.
- Complete o código nos locais indicados com '# TODO'.
- Execute o arquivo com `python exercicios_modulo11_p2.py` para testar suas validações!
"""

from typing import Any
from pydantic import BaseModel, Field


# ==============================================================================
# EXERCÍCIO #4: Schema de Usuário com Pydantic v2
# ==============================================================================
# Crie uma classe 'UsuarioSchema' herdeira de BaseModel contendo:
# 1. 'id': inteiro positivo (dica: use Field(gt=0))
# 2. 'nome': string com pelo menos 3 caracteres (dica: Field(min_length=3))
# 3. 'email': string
# 4. 'idade': inteiro opcional (padrão None)
# 5. 'ativo': booleano com valor padrão True

class UsuarioSchema(BaseModel):
    # TODO: Defina os campos tipados e com as validações requeridas aqui
    pass


# ==============================================================================
# EXERCÍCIO #5: Schemas Aninhados (Nested Models) para E-commerce
# ==============================================================================
# 1. Crie o schema 'ItemSchema':
#    - 'nome': str
#    - 'preco': float maior que zero (gt=0)
#    - 'quantidade': int maior que zero (gt=0)
#
# 2. Crie o schema 'PedidoSchema':
#    - 'id_pedido': int
#    - 'cliente': str
#    - 'itens': lista de ItemSchema (list[ItemSchema])
#    - Adicione um método 'calcular_total(self) -> float' que soma (preco * quantidade) de cada item.

class ItemSchema(BaseModel):
    # TODO: Defina os campos do item
    pass


class PedidoSchema(BaseModel):
    # TODO: Defina os campos do pedido e o método calcular_total
    pass


# ==============================================================================
# ÁREA DE TESTES (Rode este arquivo para verificar suas implementações!)
# ==============================================================================
if __name__ == "__main__":
    print("--- Testando Exercício 4 ---")
    try:
        user = UsuarioSchema(id=1, nome="Ana", email="ana@email.com")
        print("✅ Usuário criado com sucesso:", user.model_dump())
    except Exception as e:
        print("❌ Erro no Exercício 4:", e)

    print("\n--- Testando Exercício 5 ---")
    try:
        item1 = ItemSchema(nome="Teclado", preco=150.0, quantidade=2)
        item2 = ItemSchema(nome="Mouse", preco=80.0, quantidade=1)
        pedido = PedidoSchema(id_pedido=101, cliente="Carlos", itens=[item1, item2])
        print(f"✅ Pedido de {pedido.cliente} criado. Total: R$ {pedido.calcular_total():.2f}")
    except Exception as e:
        print("❌ Erro no Exercício 5:", e)
