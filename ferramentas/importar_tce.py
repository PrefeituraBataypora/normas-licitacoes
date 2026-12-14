"""Baixa os atos do TCE-MS pela busca pública do site e grava em Markdown. Só usa a biblioteca padrão.

    python ferramentas/importar_tce.py                   # todos, e confere o manual do e-Sfinge
    python ferramentas/importar_tce.py otj-tce-ms-1-2021

Só o corpo do ato é gravado: considerandos, assinaturas, notas de rodapé e anexos ficam na fonte.
O manual do e-Sfinge não é baixado: estadual/manual-e-sfinge.md guarda trechos, e este programa avisa quando
algum deles deixa de existir no manual publicado.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
import urllib.parse
import urllib.request

from validar import RAIZ, ler_ficha

BUSCA = "https://portal-services.tce.ms.gov.br/portal-services/comum/1/legislacoes/busca-em-todas-legislacoes.json?"
MANUAL = "https://esfinge-portal.tce.ms.gov.br/assets/genially/manual-tecnico-e-sfinge/manual_base.html"
# arquivo: (número do ato no site, termo que o encontra, só estes artigos)
ATOS = {
    "res-tce-ms-88-2018": (1200, "manual de remessa de informações", range(17, 31)),
    "res-tce-ms-98-2018": (1696, "Regimento Interno", range(150, 158)),
    "otj-tce-ms-1-2021": (1272, "erros formais recorrentes", None),
    "res-tce-ms-225-2024": (1545, "e-Sfinge", None),
    "otj-tce-ms-3-2026": (1823, "infraestrutura rodoviária", None),
    "otj-tce-ms-7-2026": (1889, "eventos festivos", None),
}
TITULO = re.compile(r"(CAP[ÍI]TULO|T[ÍI]TULO|Se[çc][ãa]o|Subse[çc][ãa]o) [IVXLC]+\b")
NIVEIS = {"t": "##", "c": "###", "se": "####", "su": "#####"}
ARTIGO = re.compile(r"Art\. ?(\d+)[º°o]?(-[A-Z])?\.?(?=\s)")
DIVISAO = re.compile(r"(§ ?\d+[º°o]?|Par[áa]grafo [úu]nico|[IVXLC]+ ?[-–—.]|[a-z]\)|\(?Revogad)")
# as notas de alteração às vezes acabam no ano, sem ponto: "*Alterado pela Resolução nº 122, de 2 de abril de 2020"
FIM_DE_FRASE = re.compile(r"([.;:)”\"]|[;,] (e|ou)|(Alterad|Inclu[íi]d|Revogad|Acrescid|Reda[çc])[^.;]*(\.[^.;]*)?(\d{4}|/\d{4}))$")


def abrir(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=90) as r:
        return r.read()


def buscar(numero: int, termo: str) -> str:
    """Texto do ato, como o site devolve (linhas quebradas como no PDF)."""
    pagina = 1
    while True:
        dados = json.loads(abrir(BUSCA + urllib.parse.urlencode({"busca": termo, "page": pagina})))
        for ato in dados["legislacoes"]:
            if ato["id"] == numero:
                return ato["texto"]
        if not dados["pagination"]["nextPage"]:
            sys.exit(f"ato {numero} não encontrado na busca por {termo!r}")
        pagina += 1


def juntar(texto: str, artigos: range | None) -> list[tuple[str, str]]:
    """Refaz os parágrafos: (tipo, texto), com tipo "titulo", "subtitulo", "artigo" ou "texto"."""
    linhas = [re.sub(r"\s+", " ", l.replace("\f", " ")).strip() for l in texto.splitlines()]
    # número de página, cabeçalho do PDF e nota de rodapé com endereço
    linhas = [l for l in linhas if l and not re.match(r"\d{1,3}$|MANUAL DE PEÇAS OBRIGATÓRIAS$|https?://|denormas/|denormas\b|servicoes/|Baesso e Gonçalves \(2003\)", l)]
    inicio = artigos[0] if artigos else 1
    primeiro = next(i for i, l in enumerate(linhas) if re.match(rf"Art\. ?{inicio}[º°o]?\.? ", l))
    while primeiro and (TITULO.match(linhas[primeiro - 1]) or TITULO.match(linhas[primeiro - 2])):
        primeiro -= 1
    blocos: list[tuple[str, str]] = []
    ultimo = inicio - 1
    for l, seguinte in zip(linhas[primeiro:], [*linhas[primeiro + 1:], ""]):
        livre = not blocos or blocos[-1][0] in ("titulo", "subtitulo") or bool(FIM_DE_FRASE.search(blocos[-1][1]))
        m = ARTIGO.match(l)
        if m and livre and int(m[1]) in (ultimo, ultimo + 1):
            if artigos and int(m[1]) not in artigos:
                break
            ultimo = int(m[1])
            blocos.append(("artigo", l))
        elif TITULO.match(l):
            if artigos and ultimo >= artigos[-1]:
                break
            blocos.append(("titulo", l))
        elif livre and blocos[-1][0] != "titulo" and re.match(r"D[oa]s? ", l) and re.match(rf"Art\. ?{ultimo + 1}\b", seguinte):
            if artigos and ultimo >= artigos[-1]:
                break
            blocos.append(("subtitulo", l))
        elif re.match(r"Campo Grande ?[-–,/]|Conselheiro |Sala das Sess", l) and livre:
            break
        elif blocos[-1][0] == "titulo" and (" - " not in blocos[-1][1] or l.isupper() or not livre):
            separador = " " if " - " in blocos[-1][1] else " - "
            blocos[-1] = ("titulo", blocos[-1][1] + separador + l)
        elif DIVISAO.match(l) and livre:
            blocos.append(("texto", l))
        else:
            blocos[-1] = (blocos[-1][0], f"{blocos[-1][1]} {l}")
    return blocos


def converter(blocos: list[tuple[str, str]]) -> str:
    saida: list[tuple[str, str]] = []     # (âncora, texto)
    for tipo, t in blocos:
        texto = re.sub(r"([*_<>\[\]])", r"\\\1", t)
        if tipo == "titulo":
            chave = t.lower()
            saida.append(("", f"{next(n for c, n in NIVEIS.items() if chave.startswith(c))} {texto}"))
        elif tipo == "subtitulo":
            saida.append(("", f"##### {texto}"))
        elif tipo == "artigo":
            m = ARTIGO.match(t)
            ancora = f"art-{m[1]}{(m[2] or '').lower()}"
            # o site repete o artigo alterado: primeiro a redação antiga, depois a nova
            for i, (a, antigo) in enumerate(saida):
                if a == ancora:
                    saida[i] = (f"{a}-anterior", antigo + "\n\n> Redação anterior: a atual vem a seguir.")
            saida.append((ancora, f"**{t[:m.end()].strip()}** {texto[m.end():].strip()}"))
        else:
            saida.append(("", texto))
    return "\n\n".join((f'<a id="{a}"></a>\n' if a else "") + t for a, t in saida) + "\n"


def importar(nome: str) -> None:
    arquivo = RAIZ / "estadual" / f"{nome}.md"
    ficha, _ = ler_ficha(arquivo)
    texto = converter(juntar(buscar(*ATOS[nome][:2]), ATOS[nome][2]))
    cabecalho = re.sub(r"(?m)^importada_em:.*$", f"importada_em: {dt.date.today()}",
                       arquivo.read_text("utf-8").split("\n---\n", 1)[0])
    arquivo.write_text(f"{cabecalho}\n---\n\n# {ficha['norma']}\n\n> {ficha['ementa']}\n\n{texto}", "utf-8")
    print(f"{nome}: {texto.count('a id=')} artigos")


def conferir_manual() -> bool:
    """Todo parágrafo do arquivo, fora títulos e notas (>), precisa existir no manual publicado."""
    def limpar(t: str) -> str:
        return re.sub(r"[\W_]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip().lower()
    publicado = limpar(abrir(MANUAL).decode("utf-8"))
    _, texto = ler_ficha(RAIZ / "estadual" / "manual-e-sfinge.md")
    faltam = []
    for bloco in re.split(r"\n{2,}", texto):
        trecho = re.sub(r"^\*\*[^*]+\*\*", "", re.sub(r'^<a id="[^"]*"></a>\n', "", bloco.strip()))
        if trecho and trecho[0] not in "#>" and limpar(trecho) not in publicado:
            faltam.append(trecho)
    print("\n".join(f"manual do e-Sfinge mudou, reveja: {t[:150]}" for t in faltam) or "manual do e-Sfinge: trechos conferem")
    return not faltam


if __name__ == "__main__":
    for n in sys.argv[1:] or ATOS:
        importar(n)
    if not sys.argv[1:] and not conferir_manual():
        sys.exit(1)
