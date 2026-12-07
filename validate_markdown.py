import sys
import re
from pathlib import Path

def validate_markdown(file_path: str) -> bool:
    path = Path(file_path)
    if not path.exists():
        print(f"❌ ERRO: Ficheiro '{file_path}' não foi encontrado.")
        return False
    
    content = path.read_text(encoding="utf-8")
    errors = []

    # 1. Verificar Secções Obrigatórias
    required_headers = [
        r"##### 📊",
        r"##### 🛠️ Tech Stack & Tools",
        r"##### 🚀 Featured Projects",
        r"##### 📈 GitHub Stats"
    ]
    for header in required_headers:
        if not re.search(header, content):
            errors.append(f"Cabeçalho obrigatório ausente: '{header}'")

    # 2. Verificar presença do Hero Project
    if not re.search(r"🏆 \*\*\[.*?\]\(.*?\)\*\* \*\((Main / Hero Project|Hero Project)\)\*", content):
        errors.append("Bloco de Hero Project '🏆 **[Projeto]**' não foi detetado ou está mal formatado.")

    # 3. Validar Paridade de Tags HTML (<p>, <img>, <a>)
    open_p = len(re.findall(r"<p\b", content))
    close_p = len(re.findall(r"</p>", content))
    if open_p != close_p:
        errors.append(f"Desbalanceamento de tags <p>: {open_p} abertas vs {close_p} fechadas.")

    # 4. Validar Sintaxe de Links Markdown [Texto](URL)
    unclosed_links = re.findall(r"\[[^\]]+\]\([^)]*$", content, re.MULTILINE)
    if unclosed_links:
        errors.append(f"Sintaxe de link Markdown não fechada encontrada: {unclosed_links}")

    # Exibir Resultados
    if errors:
        print("❌ Validação de Markdown FALHOU com os seguintes erros:")
        for err in errors:
            print(f"   - {err}")
        return False
    
    print("✅ Validação de Markdown concluída com sucesso! Todos os testes passaram.")
    return True

if __name__ == "__main__":
    file_to_test = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    success = validate_markdown(file_to_test)
    if not success:
        sys.exit(1)
