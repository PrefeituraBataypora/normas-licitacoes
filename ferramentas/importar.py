"""Baixa as normas dos sites oficiais e grava em Markdown.

    pip install lxml==6.2.1
    python ferramentas/importar.py            # todas
    python ferramentas/importar.py lei-14133-2021 decreto-84-2023

As municipais vêm do repositório do portal Legislação Municipal (PrefeituraBataypora/leis-bataypora).

Reimportar não apaga a ficha: só troca o texto e a data `importada_em`. Depois, veja no
"git diff" o que mudou, revise e atualize `conferida_em` e `conferida_por`.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urljoin

from lxml import html

from validar import RAIZ, ler_ficha

COMPRAS = "https://www.gov.br/compras/pt-br/acesso-a-informacao/legislacao/instrucoes-normativas/"
FONTES = {
    "lei-14133-2021": "https://www2.camara.leg.br/legin/fed/lei/2021/lei-14133-1-abril-2021-791222-normaatualizada-pl.html",
    "in-seges-58-2022": COMPRAS + "instrucao-normativa-seges-no-58-de-8-de-agosto-de-2022",
    "in-seges-me-65-2021": COMPRAS + "instrucao-normativa-seges-me-no-65-de-7-de-julho-de-2021",
    "in-seges-me-81-2022": COMPRAS + "instrucao-normativa-seges-me-no-81-de-25-de-novembro-de-2022",
}
PORTAL = "https://prefeiturabataypora.github.io/leis-bataypora/"
PORTAL_MD = "https://raw.githubusercontent.com/PrefeituraBataypora/leis-bataypora/main/docs/"
# O portal traz o texto original: o aviso aponta a redação nova, que fica no decreto que alterou.
AVISOS = {
    ("decreto-28-2023", "art-18"): "**Redação original.** O art. 18 foi alterado pelo [Decreto Municipal 56/2024](decreto-56-2024.md).",
    ("decreto-87-2023", "art-5"): "**Redação original.** O [Decreto Municipal 57/2024](decreto-57-2024.md) acrescentou os incisos V e VI ao § 2º.",
}
# Trechos em que o portal difere do Diário Oficial, que prevalece: (portal, Diário Oficial).
CORRECOES = {
    "decreto-70-2026": [("Até 10 (dez) dias antes do prazo", "Até 15 (quinze) dias antes do prazo"),
                        ("na hipótese do §2° do art. 12", "na hipótese do §2° do art. 13")],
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


def converter_portal(md: str, pasta: str, nome: str) -> str:
    """Markdown do portal municipal -> Markdown comum do GitHub."""
    texto = md.split("<!-- início do texto -->", 1)[1]
    texto = re.sub(r"(?m)^\{ \.centro \}\n?", "", texto)

    def endereco(m: re.Match) -> str:  # ../2023/decreto-87-2023.md -> página no portal
        if m[1].startswith(("http", "#")):
            return m[0]
        return "](" + urljoin(f"{PORTAL}{pasta}/", re.sub(r"\.md(?=#|$)", "/", m[1])) + ")"

    texto = re.sub(r"\]\(([^)\s]+)\)", endereco, texto)
    for portal, diario in CORRECOES.get(nome, []):
        if texto.count(portal) != 1:
            raise SystemExit(f"{nome}: o portal mudou; reveja a correção de {portal!r}")
        texto = texto.replace(portal, diario)
    blocos, usados = [], {}
    for bloco in re.split(r"\n{2,}", texto.strip()):
        m = re.search(r"\n?\{ #(art-[\w-]+) \}", bloco)
        if m:
            usados[m[1]] = usados.get(m[1], 0) + 1
            repetido = f"-{usados[m[1]]}" if usados[m[1]] > 1 else ""  # o decreto repetiu o número
            bloco = f'<a id="{m[1]}{repetido}"></a>\n' + bloco.replace(m[0], "")
        blocos.append(bloco)
        if m and (nome, m[1]) in AVISOS:
            blocos.append("> " + AVISOS[nome, m[1]])
    return "\n\n".join(blocos) + "\n"


def baixar(url: str) -> bytes:
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=90) as r:
        return r.read()


def importar(nome: str) -> None:
    municipal = nome not in FONTES
    arquivo = RAIZ / ("municipal" if municipal else "federal") / f"{nome}.md"
    ficha, _ = ler_ficha(arquivo)
    if municipal:
        pasta = f"decretos/{nome[-4:]}"
        texto = converter_portal(baixar(f"{PORTAL_MD}{pasta}/{nome}.md").decode("utf-8"), pasta, nome)
    else:
        texto = converter([p for p in paragrafos(baixar(FONTES[nome])) if p[1] != ficha["ementa"]])
    if texto.count('<a id="art-') < (1 if municipal else 5):
        sys.exit(f"{nome}: o site mudou de formato; o arquivo não foi alterado.")
    cabecalho = re.sub(r"(?m)^importada_em:.*$", f"importada_em: {dt.date.today()}",
                       arquivo.read_text("utf-8").split("\n---\n", 1)[0])
    arquivo.write_text(f"{cabecalho}\n---\n\n# {ficha['norma']}\n\n> {ficha['ementa']}\n\n{texto}", "utf-8")
    print(f"{nome}: {texto.count('a id=')} artigos")


if __name__ == "__main__":
    for n in sys.argv[1:] or [*FONTES, *sorted(a.stem for a in (RAIZ / "municipal").glob("decreto-*.md"))]:
        importar(n)
