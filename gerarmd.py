import os

# O ponto "." significa "procurar nesta mesma pasta onde este script está"
pasta_origem = "." 
arquivo_saida = "curso_completo.md"

with open(arquivo_saida, "w", encoding="utf-8") as f_out:
    f_out.write("# Compilado de Exercícios - Curso de Python\n\n")
    
    # Percorre todas as pastas e subpastas
    for root, dirs, files in os.walk(pasta_origem):
        # Ignora a pasta __pycache__ e o próprio ficheiro gerado
        if "__pycache__" in root or ".git" in root:
            continue
            
        for file in files:
            if file.endswith(".py") and file != "gerar_md.py": # Pega apenas ficheiros Python
                caminho_completo = os.path.join(root, file)
                
                # Escreve o nome do ficheiro no Markdown
                f_out.write(f"## Ficheiro: `{caminho_completo}`\n\n")
                f_out.write("```python\n")
                
                # Lê o conteúdo do ficheiro e escreve no Markdown
                try:
                    with open(caminho_completo, "r", encoding="utf-8") as f_in:
                        conteudo = f_in.read()
                        f_out.write(conteudo)
                        if not conteudo.endswith("\n"):
                            f_out.write("\n")
                except Exception as e:
                    f_out.write(f"# Erro ao ler o ficheiro: {e}\n")
                
                f_out.write("```\n\n---\n\n")

print(f"Pronto! Ficheiro '{arquivo_saida}' gerado com sucesso!")