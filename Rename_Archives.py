from pathlib import Path
import uuid


SCRIPT_PATH = Path(__file__).resolve()
PASTA = SCRIPT_PATH.parent


def listar_arquivos(pasta):
    arquivos = []

    for caminho in pasta.iterdir():
        if not caminho.is_file():
            continue

        if caminho.resolve() == SCRIPT_PATH:
            continue

        arquivos.append(caminho)

    return sorted(arquivos, key=lambda item: item.name.lower())


def renomear_arquivos(pasta):
    arquivos = listar_arquivos(pasta)

    if not arquivos:
        print("Nenhum arquivo encontrado na pasta.")
        return

    print(f"Encontrados {len(arquivos)} arquivo(s). Renomeando...\n")

    temporarios = []
    for arquivo in arquivos:
        temp = pasta / f"_temp_{uuid.uuid4().hex}{arquivo.suffix}"
        arquivo.rename(temp)
        temporarios.append((arquivo.name, temp))

    for indice, (nome_original, temp) in enumerate(temporarios, start=1):
        novo_arquivo = pasta / f"{indice}{temp.suffix}"
        temp.rename(novo_arquivo)
        print(f"  {nome_original}  ->  {novo_arquivo.name}")

    print(f"\nPronto! {len(arquivos)} arquivo(s) renomeado(s).")


if __name__ == "__main__":
    try:
        renomear_arquivos(PASTA)
    finally:
        input("\nPressione ENTER para fechar...")
