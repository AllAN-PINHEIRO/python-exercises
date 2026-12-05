from typing import Any

def processar_pedidos(pedidos: list[dict[str, Any]], desconto_padrao: float =0.0) -> list[float]:
    pedidos_processados: list[float] = []
    for pedido in pedidos:
        valor_final: float = pedido["valor"] - (pedido["valor"] * desconto_padrao)
        pedidos_processados.append(valor_final)
    return pedidos_processados