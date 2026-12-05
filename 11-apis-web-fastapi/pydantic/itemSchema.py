from pydantic import BaseModel, Field

class ItemSchema(BaseModel):
    nome: str
    preco: float = Field(gt=0)
    quantidade: int = Field(ge=1)

class PedidoSchema(BaseModel):
    id: int
    itens: list[ItemSchema]


    def calcular_total(self) -> float:
        return sum(item.quantidade * item.preco for item in self.itens)



if __name__ == "__main__":
    item1 = ItemSchema(nome="Teclado", preco=150.0, quantidade=2)
    item2 = ItemSchema(nome="Mouse", preco=80.0, quantidade=1)
    
    pedido = PedidoSchema(id=1001, itens=[item1, item2])
    print(f"Pedido #{pedido.id} | Total: R$ {pedido.calcular_total():.2f}")