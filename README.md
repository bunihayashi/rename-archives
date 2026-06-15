# Rename Archives

Script Python para renomear todos os arquivos de uma pasta para uma sequencia numerica simples:

```text
foto-final.png      -> 1.png
audio-corte.mp3     -> 2.mp3
thumb antiga.jpg    -> 3.jpg
```

Ele foi feito para organizar rapidamente arquivos soltos antes de edicoes, automacoes ou importacoes em outros programas.

## O que ele faz

- Usa a pasta onde `Rename_Archives.py` esta salvo como alvo.
- Lista apenas arquivos, ignorando subpastas.
- Ignora o proprio `Rename_Archives.py`.
- Ordena os arquivos por nome, sem diferenciar maiusculas e minusculas.
- Renomeia primeiro para nomes temporarios unicos.
- Depois renomeia para `1.ext`, `2.ext`, `3.ext`, preservando a extensao original.
- Mostra no terminal o mapeamento de cada nome antigo para o novo.

O passo temporario evita conflito quando ja existem arquivos como `1.jpg`, `2.jpg` ou nomes parecidos na pasta.

## Como usar

1. Copie `Rename_Archives.py` para a pasta que voce quer organizar.
2. Confira se aquela pasta contem somente os arquivos que voce quer renomear.
3. Execute:

```powershell
python Rename_Archives.py
```

No Windows, voce tambem pode dar dois cliques no arquivo se o Python estiver associado a `.py`.

## Exemplo

Antes:

```text
Cena B.png
Cena A.png
Narracao.wav
Rename_Archives.py
```

Depois:

```text
1.png
2.png
3.wav
Rename_Archives.py
```

## Aviso

Esse script altera nomes de arquivos de verdade. Use em uma copia da pasta quando estiver lidando com material importante.

O script nao cria backup e nao desfaz automaticamente a renomeacao.

## Requisitos

- Python 3.8 ou superior.
- Nao precisa instalar bibliotecas externas.

## Validacao

Para checar sintaxe:

```powershell
python -m py_compile Rename_Archives.py
```

## Licenca

Distribuido sob licenca MIT. Veja [LICENSE](LICENSE).
