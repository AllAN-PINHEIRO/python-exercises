from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class ProdutoSchema(BaseModel):
    # Field(...) permite adicionar regras extras além do tipo.
    # ... significa que é obrigatório. min_length=3 impede nomes muito curtos.
    nome: str = Field(..., min_length=3, description="Nome do produto")
    
    # ge=0 (Greater than or Equal) garante que não teremos preços negativos.
    preco: float = Field(..., ge=0)
    
    # Optional significa que o cliente pode não enviar a categoria. Se não enviar, será None.
    categoria: Optional[str] = None 

# Vamos testar o Pydantic na prática:
dados_da_internet = {
    "nome": "Mouse",
    "preco": "59.90", # Repare: veio como string!
    # categoria foi esquecida
}

# Ao instanciar a classe, o Pydantic faz a mágica:
produto = ProdutoSchema(**dados_da_internet)

print(produto.nome) # Imprime: Mouse
print(type(produto.preco)) # Imprime: <class 'float'>. Ele converteu a string "59.90" para float sozinho!