import argparse
import re
from pathlib import Path

def update_readme_hero(readme_path: str, project_info: dict):
    readme_file = Path(readme_path)
    if not readme_file.exists():
        raise FileNotFoundError(f"Ficheiro '{readme_path}' não foi encontrado.")
    
    content = readme_file.read_text(encoding="utf-8")
    
    hero_block = (
        f"🏆 **[{project_info['title']}]({project_info['url']})** *(Main / Hero Project)*\n"
        f"> **{project_info['subtitle']}**\n"
        f"* ⚡ **Core Tech**: {project_info['tech']}\n"
        f"* 🎯 **Impact & Precision**: {project_info['impact']}\n"
        f"* 📈 **Business Value**: {project_info['business']}\n"
    )

    # Tenta substituir o bloco de Hero Project existente
    pattern = r"(##### 🚀 Featured Projects\n\n)(🏆 \*\*\[.*?)(?=\n\n📊 \*\*\[|\n---)"
    if re.search(pattern, content, flags=re.DOTALL):
        updated_content = re.sub(pattern, f"\\1{hero_block}", content, flags=re.DOTALL)
    else:
        # Fallback se não encontrar o bloco anterior: insere logo abaixo do cabeçalho de Featured Projects
        header_pattern = r"(##### 🚀 Featured Projects\n\n)"
        if re.search(header_pattern, content):
            updated_content = re.sub(header_pattern, f"\\1{hero_block}\n", content)
        else:
            updated_content = content + f"\n\n##### 🚀 Featured Projects\n\n{hero_block}"

    readme_file.write_text(updated_content, encoding="utf-8")
    print(f"✅ README.md atualizado com sucesso com o projeto '{project_info['title']}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Atualiza o Hero Project no README.md")
    parser.add_argument("--title", required=True, help="Nome do Projeto")
    parser.add_argument("--url", required=True, help="URL do Repositório")
    parser.add_argument("--subtitle", required=True, help="Subtítulo do Projeto")
    parser.add_argument("--tech", required=True, help="Tech Stack")
    parser.add_argument("--impact", required=True, help="Impacto / Métricas")
    parser.add_argument("--business", required=True, help="Business Value")
    parser.add_argument("--file", default="README.md", help="Caminho do ficheiro README (padrão: README.md)")

    args = parser.parse_args()
    args_dict = vars(args)
    file_path = args_dict.pop("file")
    update_readme_hero(file_path, args_dict)
