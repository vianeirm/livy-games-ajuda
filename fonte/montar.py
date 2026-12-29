"""Monta o site da ajuda a partir de fonte/paginas/*.html.

Cada página começa com duas linhas de cabeçalho:
    titulo: <título da página>
    resumo: <uma frase para a lista e para os buscadores>
e o resto é o conteúdo em HTML. A ordem do menu vem de PAGINAS.

Saída: site/<pagina>/index.html (endereços limpos, como /trilha/) e site/guia.html, com todas as páginas
juntas, que é a fonte do PDF (fonte/pdf.sh).
"""
import html
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = RAIZ / "fonte" / "paginas"
SITE = RAIZ / "site"

# (arquivo, grupo do menu)
PAGINAS = [
    ("inicio", None),
    ("primeiros-passos", "Para começar"),
    ("partida", "Para começar"),
    ("trilha", "Jogos"),
    ("damas", "Jogos"),
    ("xadrez", "Jogos"),
    ("velha", "Jogos"),
    ("sinuca", "Jogos"),
    ("setas", "Jogos"),
    ("blocos", "Jogos"),
    ("frutas", "Jogos"),
    ("pais", "Para os adultos"),
    ("amigos", "Para os adultos"),
    ("privacidade", "Para os adultos"),
]


def ler(nome):
    texto = (FONTE / f"{nome}.html").read_text(encoding="utf-8")
    cabeca, corpo = texto.split("\n\n", 1)
    meta = dict(linha.split(": ", 1) for linha in cabeca.splitlines())
    return meta["titulo"], meta["resumo"], corpo.strip()


def endereco(nome, prefixo):
    return f"{prefixo}" if nome == "inicio" else f"{prefixo}{nome}/"


def menu(atual, prefixo):
    partes, grupo = [], None
    for nome, g in PAGINAS:
        if nome == "inicio":
            continue
        if g != grupo:
            if grupo is not None:
                partes.append("</ul>")
            partes.append(f'<p class="grupo">{html.escape(g)}</p><ul>')
            grupo = g
        titulo = ler(nome)[0]
        classe = ' class="atual"' if nome == atual else ""
        partes.append(f'<li><a{classe} href="{endereco(nome, prefixo)}">{html.escape(titulo)}</a></li>')
    partes.append("</ul>")
    return "\n".join(partes)


def pagina(nome):
    titulo, resumo, corpo = ler(nome)
    prefixo = "./" if nome == "inicio" else "../"
    corpo = corpo.replace('src="img/', f'src="{prefixo}img/').replace('href="/', f'href="{prefixo}')
    titulo_aba = "Ajuda do Livy Games" if nome == "inicio" else f"{titulo} | Ajuda do Livy Games"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo_aba)}</title>
<meta name="description" content="{html.escape(resumo)}">
<link rel="icon" href="{prefixo}img/icone.png">
<link rel="stylesheet" href="{prefixo}estilo.css">
</head>
<body>
<header class="topo"><a class="marca" href="{prefixo}"><img src="{prefixo}img/icone.png" alt="" width="40" height="40"> Ajuda do Livy Games</a></header>
<div class="corpo">
<nav class="menu" aria-label="Páginas da ajuda">
{menu(nome, prefixo)}
<p class="grupo"><a href="{prefixo}livy-games-ajuda.pdf">Baixar tudo em PDF</a></p>
</nav>
<main>
{"" if nome == "inicio" else f"<h1>{html.escape(titulo)}</h1>"}
{corpo}
</main>
</div>
<footer class="rodape"><a href="https://livygames.com.br">livygames.com.br</a> · <a href="https://livygames.com.br/privacidade/">Política de privacidade</a></footer>
</body>
</html>
"""


def guia():
    """Todas as páginas numa só, com capa, para virar PDF."""
    secoes = []
    for nome, _ in PAGINAS:
        titulo, _, corpo = ler(nome)
        if nome == "inicio":
            continue
        corpo = corpo.replace('href="/', 'href="#')
        corpo = re.sub(r'href="#([a-z-]+)/"', r'href="#\1"', corpo)
        secoes.append(f'<section class="secao" id="{nome}"><h1>{html.escape(titulo)}</h1>\n{corpo}\n</section>')
    indice = "\n".join(
        f'<li><a href="#{n}">{html.escape(ler(n)[0])}</a></li>' for n, _ in PAGINAS if n != "inicio"
    )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head><meta charset="utf-8"><title>Ajuda do Livy Games</title><link rel="stylesheet" href="estilo.css"></head>
<body class="guia">
<section class="capa">
<img src="img/logo.webp" alt="Livy Games" width="420">
<h1>Ajuda do Livy Games</h1>
<p>Como jogar cada jogo, as regras e as dicas para a família.</p>
<p class="endereco">ajuda.livygames.com.br</p>
</section>
<section class="secao"><h1>Sumário</h1><ol class="sumario">{indice}</ol></section>
{"".join(secoes)}
</body>
</html>
"""


def main():
    for nome, _ in PAGINAS:
        destino = SITE / "index.html" if nome == "inicio" else SITE / nome / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(nome), encoding="utf-8", newline="\n")
    (SITE / "guia.html").write_text(guia(), encoding="utf-8", newline="\n")
    print(f"{len(PAGINAS)} páginas e o guia em {SITE}")


if __name__ == "__main__":
    main()
