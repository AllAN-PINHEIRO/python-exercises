import requests


# 1. Constantes de configuração
BASE_URL = "http://127.0.0.1:8000"
HEADERS_ADMIN = {"x-user-role": "admin"}
HEADERS_LEITOR = {"x-user-role": "leitor"}


def criar_autor(nome: str, heards: dict) ->int | None:
    # 2. Cadastros iniciais (perfil admin)
    resp = requests.post(
        f"{BASE_URL}/autores/",
        json={"nome": nome},
        headers=heards,
    )
    print("POST /autores/ -> Status:", resp.status_code) 
    if resp.status_code == 201:
        autor_id = resp.json()["id"]
        print("ID do autor criado:", autor_id)
        return autor_id

    print("Mensagem de erro:", resp.json()["detail"])
    return None

def criar_livro(titulo:str, copias:int, heards: dict) -> int |None:
    resp = requests.post(
            f"{BASE_URL}/livros/",
            json={  "titulo": titulo,
                    "copias_disponiveis": copias},
            headers=heards,
     )
    print("Status -> ", resp.status_code)
    if resp.status_code == 201:
        livro = resp.json()["id"]
        print("status", resp.status_code)
        return livro
    print("mensagem de erro", resp.json()["detail"])
    return None
     

def criar_livro_autor(livro_id: int, autor_id:int, heards:dict) ->int |None:

    resp = requests.post(
        f"{BASE_URL}/livros/{livro_id}/autores/{autor_id}",
        headers=heards
    )

    print("Status ->", resp.status_code)
    if resp.status_code ==201:
        livro_autor = resp.json()
        print("autores associados: ", livro_autor["autores"])
        return livro_autor["id"]
    print("mensagem de Erro -> ", resp.json()["detail"])
    return None

def criar_leitores(nome:str, email:str, headers: dict) ->int | None:
    resp = requests.post(
        f"{BASE_URL}/leitores/",
        json={"nome": nome,
              "email": email},
        headers=headers,
    )
    print("Status", resp.status_code)
    leitor = resp.json()
    if resp.status_code==201:
        print("leitor ->", leitor["nome"])
        return leitor["id"]
    print("erro", leitor["detail"])
        
def criar_emprestimo(livro_id: int, leitor_id:int, heards:dict) ->dict | None:
    resp = requests.post(
        f"{BASE_URL}/emprestimos/{livro_id}/leitor/{leitor_id}",
        headers=heards
    )
    print("Status", resp.status_code)
    emprestimo = resp.json()
    if resp.status_code == 201:
        print("dados do emprestimo ->", emprestimo)
        return emprestimo

    print("mensagem de erro: ", emprestimo["detail"])
    return None

def devolver_empretimo(emprestimo_id:int, heards: dict) ->dict |None:
    resp = requests.patch(
        f"{BASE_URL}/emprestimos/{emprestimo_id}",
        headers=heards
    )
    print("Statu: ", resp.status_code)
    devolucao = resp.json()
    if resp.status_code == 200:
        print("devolução registrada: ", devolucao["devolvido_em"])
        return devolucao
    print("Erro: ", devolucao["detail"])
    return None

def listar_livros(pag:dict, apenas_disponiveis, headers: dict) -> list[dict] | None:
    resp = requests.get(
        f"{BASE_URL}/livros",
        params={
            **pag,
            "apenas_disponiveis": apenas_disponiveis,
        },
        headers=headers  
    )
    print("Status:", resp.status_code)
    livros = resp.json()

    if resp.status_code == 200:
        for livro in livros:
            print("Título ->", livro["titulo"])
        return livros

    print("Erro:", livros["detail"])
    return None


if __name__ == "__main__":
     #autor= criar_autor("Machado de Assis", HEADERS_ADMIN)
     #criar_livro("Dom Casmurro", 2, HEADERS_ADMIN)
     #criar_livro_autor(1,1, HEADERS_ADMIN)
     #criar_leitores("Samantha", "samantha@x.com", HEADERS_ADMIN)
     #criar_emprestimo(1,1,HEADERS_LEITOR)
     #devolver_empretimo(4, HEADERS_LEITOR)
     listar_livros({"skip": 0, "limit": 10}, False, HEADERS_LEITOR)