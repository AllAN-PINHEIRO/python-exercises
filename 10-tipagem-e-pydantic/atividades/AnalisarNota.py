#exercicio 3

def analisar_nota(notas: list[float]) -> tuple[float, float]:
    media = sum(notas) / len(notas)
    maior_nota = max(notas)
    return media, maior_nota
