"""Confere as fichas e atualiza o índice do README. Só usa a biblioteca padrão.

    python ferramentas/validar.py            # confere e reescreve o índice
    python ferramentas/validar.py --conferir # não grava; falha se algo estiver errado (CI)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PASTAS = {"federal": "Federais", "estadual": "Estaduais (TCE-MS)", "municipal": "Municipais (Batayporã)"}
OBRIGATORIOS = ("norma", "ementa", "assunto", "situacao", "aplica", "fonte", "importada_em", "conferida_em", "conferida_por")
SITUACOES = ("vigente", "alterada", "revogada")
APLICA = ("sempre", "recurso_federal", "registro_de_precos", "referencia")
INICIO, FIM = "<!-- indice -->", "<!-- /indice -->"


def ler_ficha(arquivo: Path) -> tuple[dict, str]:
    """Ficha simples: "campo: valor" e listas "[a, b]"."""
    partes = arquivo.read_text("utf-8").split("\n---\n", 1)
    if len(partes) != 2 or not partes[0].startswith("---\n"):
        raise ValueError("falta a ficha entre linhas ---")
    ficha = {}
    for linha in partes[0].splitlines()[1:]:
        if not linha.strip():
            continue
        campo, sep, valor = linha.partition(":")
        if not sep:
            raise ValueError(f"linha da ficha sem dois-pontos: {linha}")
        valor = valor.strip().strip('"')
        ficha[campo.strip()] = [v.strip() for v in valor[1:-1].split(",") if v.strip()] if valor.startswith("[") else valor
    return ficha, partes[1]


def conferir(arquivo: Path) -> tuple[dict, list[str]]:
    try:
        ficha, texto = ler_ficha(arquivo)
    except ValueError as e:
        return {}, [str(e)]
    erros = [f"falta o campo {c}" for c in OBRIGATORIOS if c not in ficha]
    erros += [f"o campo {c} está vazio" for c in ("norma", "ementa", "assunto", "fonte", "importada_em") if c in ficha and not ficha[c]]
    if ficha.get("situacao") not in SITUACOES:
        erros.append(f"situacao deve ser uma de {SITUACOES}")
    if ficha.get("aplica") not in APLICA:
        erros.append(f"aplica deve ser um de {APLICA}")
    for c in ("importada_em", "conferida_em"):
        if ficha.get(c):
            try:
                dt.date.fromisoformat(ficha[c])
            except ValueError:
                erros.append(f"{c} deve ser AAAA-MM-DD")
    if bool(ficha.get("conferida_em")) != bool(ficha.get("conferida_por")):
        erros.append("preencha conferida_em e conferida_por juntos")
    ids = re.findall(r'<a id="([^"]+)">', texto)
    if not ids:
        erros.append('nenhum artigo marcado com <a id="art-N"></a>')
    erros += [f"artigo repetido: {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    if ficha.get("trecho"):  # só parte da norma: a sequência não começa em 1 e pode haver outras marcas
        return ficha, erros
    erros += [f"marca fora do padrão art-N: {i}" for i in ids if not re.match(r"art-\d+", i)]
    numeros = sorted({int(re.match(r"art-(\d+)", i)[1]) for i in ids})
    ausentes = [int(n) for n in ficha.get("artigos_ausentes") or []]  # números que a própria norma pulou
    erros += [f"falta o artigo {n}" for n in range(1, (numeros or [0])[-1]) if n not in numeros + ausentes]
    return ficha, erros


def main() -> int:
    so_conferir = "--conferir" in sys.argv
    falhas, indice = [], []
    for pasta, titulo in PASTAS.items():
        arquivos = [a for a in (RAIZ / pasta).glob("*.md") if a.name != "README.md"]
        arquivos.sort(key=lambda a: [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", a.stem)])
        arquivos.sort(key=lambda a: a.stem[-4:])
        if not arquivos:
            continue
        indice += [f"### {titulo}", "", "| Norma | Assunto | Situação | Aplica | Conferida em |", "|---|---|---|---|---|"]
        for a in arquivos:
            ficha, erros = conferir(a)
            falhas += [f"{a.relative_to(RAIZ)}: {e}" for e in erros]
            if not erros:
                indice.append(f"| [{ficha['norma']}]({pasta}/{a.name}) | {', '.join(ficha['assunto'])} | {ficha['situacao']} | "
                              f"`{ficha['aplica']}` | {ficha['conferida_em'] or '**pendente**'} |")
        indice.append("")
    readme = RAIZ / "README.md"
    atual = readme.read_text("utf-8")
    novo = re.sub(f"{INICIO}.*{FIM}", lambda _: f"{INICIO}\n" + "\n".join(indice) + FIM, atual, flags=re.S)
    if not falhas and novo != atual:
        if so_conferir:
            falhas.append("README.md: índice desatualizado; rode python ferramentas/validar.py")
        else:
            readme.write_text(novo, "utf-8")
    print("\n".join(falhas) or "Tudo certo.")
    return bool(falhas)


if __name__ == "__main__":
    sys.exit(main())
