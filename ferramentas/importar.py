"""Baixa as normas federais dos sites oficiais e grava em Markdown.

    pip install lxml==6.2.1
    python ferramentas/importar.py            # todas
    python ferramentas/importar.py lei-14133-2021

Reimportar não apaga a ficha: só troca o texto e a data `importada_em`. Depois, veja no
"git diff" o que mudou, revise e atualize `conferida_em` e `conferida_por`.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import urllib.request
from pathlib import Path

from lxml import html

from validar import RAIZ, ler_ficha

COMPRAS = "https://www.gov.br/compras/pt-br/acesso-a-informacao/legislacao/instrucoes-normativas/"
FONTES = {
    "lei-14133-2021": "https://www2.camara.leg.br/legin/fed/lei/2021/lei-14133-1-abril-2021-791222-normaatualizada-pl.html",
    "in-seges-58-2022": COMPRAS + "instrucao-normativa-seges-no-58-de-8-de-agosto-de-2022",
    "in-seges-me-65-2021": COMPRAS + "instrucao-normativa-seges-me-no-65-de-7-de-julho-de-2021",
    "in-seges-me-81-2022": COMPRAS + "instrucao-normativa-seges-me-no-81-de-25-de-novembro-de-2022",
}
NIVEIS = {"TÍTULO": "##", "CAPÍTULO": "###", "Seção": "####", "Subseção": "#####"}


def paragrafos(pagina: bytes) -> list[tuple[bool, str]]:
    """(centralizado, texto) de cada parágrafo da norma."""
    doc = html.fromstring(pagina.decode("utf-8"))
    corpo = doc.xpath('//*[@id="parent-fieldname-text"]')  # Compras.gov.br
    camara = not corpo
    saida = []
    for p in (doc.body if camara else corpo[0]).iter("p"):
        if camara:  # quebras de linha do arquivo, sem significado
            for no in p.iter():
                no.text = no.text and no.text.replace("\n", " ")
                no.tail = no.tail and no.tail.replace("\n", " ")
        for br in p.iter("br"):
            br.tail = "\n" + (br.tail or "")
        centro = "center" in (p.get("align") or "") + (p.get("style") or "")
        for linha in p.text_content().split("\n"):
            linha = re.sub(r"\s+", " ", linha.replace("​", "")).strip()
            if linha:
                saida.append((centro, linha))
    return saida


def converter(pars: list[tuple[bool, str]]) -> str:
    blocos: list[str] = []
    ultimo = 0          # número do último artigo da própria norma
    citando = False     # dentro de texto que a norma insere em outra lei
    i = 0
    while i < len(pars):
        centro, t = pars[i]
        i += 1
        if t in ("CÂMARA DOS DEPUTADOS", "Centro de Documentação e Informação") or re.match(r"LEI Nº .* DE 20\d\d$", t):
            continue
        palavra = t.split(" ")[0]
        if centro and palavra in NIVEIS and not citando:
            nome = pars[i][1] if i < len(pars) and pars[i][0] else ""
            i += bool(nome)
            blocos.append(f"{NIVEIS[palavra]} {t}" + (f" - {nome}" if nome else ""))
            continue
        # os asteriscos e traços baixos do texto não podem virar formatação
        texto = re.sub(r"([*_<>\[\]])", r"\\\1", t)
        m = re.match(r"Art\. ?(\d+)(?:º|°|o)?(-[A-Z])?\.?(?=\s)", t)
        if m and int(m[1]) == ultimo + (0 if m[2] else 1):
            ultimo, citando = int(m[1]), False
            rotulo = t[:m.end()].strip()
            blocos.append(f'<a id="art-{m[1]}{(m[2] or "").lower()}"></a>\n**{rotulo}** {texto[m.end():].strip()}')
            continue
        if t[0] in '"“':
            citando = True
        blocos.append(("> " if citando else "") + re.sub(r"^(\d+)\.", r"\1\\.", texto))
        if re.search(r'["”](?:\s*\(NR\))?\s*$', t):
            citando = False
    return "\n\n".join(blocos) + "\n"


def importar(nome: str) -> None:
    arquivo = RAIZ / "federal" / f"{nome}.md"
    ficha, _ = ler_ficha(arquivo)
    pedido = urllib.request.Request(FONTES[nome], headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=90) as r:
        texto = converter([p for p in paragrafos(r.read()) if p[1] != ficha["ementa"]])
    if texto.count('<a id="art-') < 5:
        sys.exit(f"{nome}: o site mudou de formato; o arquivo não foi alterado.")
    cabecalho = re.sub(r"(?m)^importada_em:.*$", f"importada_em: {dt.date.today()}",
                       arquivo.read_text("utf-8").split("\n---\n", 1)[0])
    arquivo.write_text(f"{cabecalho}\n---\n\n# {ficha['norma']}\n\n> {ficha['ementa']}\n\n{texto}", "utf-8")
    print(f"{nome}: {texto.count('a id=')} artigos")


if __name__ == "__main__":
    for n in sys.argv[1:] or FONTES:
        importar(n)
