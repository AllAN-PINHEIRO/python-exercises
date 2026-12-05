from typing import Union, Optional
#exercicio 2

def buscar_produto(produtos: list[dict[str, any]], produto_id: Union[int, str]) -> Optional[dict[str, any]]:
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    return None