# Normas de licitações e compras públicas

Textos da Lei 14.133/2021 e das normas que a complementam, inclusive as do Tribunal de Contas do Estado
(TCE-MS), em Markdown, para consulta, comparação entre
versões e uso por ferramentas de conferência de ETP e TR.

> **Não substitui a publicação oficial.** Em caso de diferença, vale o Diário Oficial. Norma com conferência
> **pendente** foi importada do site oficial, mas ainda não passou pela revisão jurídica.

## Índice

<!-- indice -->
### Federais

| Norma | Assunto | Situação | Aplica | Conferida em |
|---|---|---|---|---|
| [IN SEGES/ME 65/2021](federal/in-seges-me-65-2021.md) | pesquisa de preços | vigente | `recurso_federal` | **pendente** |
| [Lei 14.133/2021](federal/lei-14133-2021.md) | licitações, contratos, planejamento, ETP, TR | alterada | `sempre` | **pendente** |
| [IN SEGES 58/2022](federal/in-seges-58-2022.md) | ETP | vigente | `recurso_federal` | **pendente** |
| [IN SEGES/ME 81/2022](federal/in-seges-me-81-2022.md) | TR | vigente | `recurso_federal` | **pendente** |

### Estaduais (TCE-MS)

| Norma | Assunto | Situação | Aplica | Conferida em |
|---|---|---|---|---|
| [Resolução TCE-MS 88/2018](estadual/res-tce-ms-88-2018.md) | remessa ao TCE-MS, controle prévio | alterada | `referencia` | **pendente** |
| [Regimento Interno do TCE-MS (Resolução 98/2018)](estadual/res-tce-ms-98-2018.md) | controle prévio de editais | alterada | `sempre` | **pendente** |
| [OTJ TCE-MS 1/2021](estadual/otj-tce-ms-1-2021.md) | habilitação, editais | vigente | `sempre` | **pendente** |
| [Resolução TCE-MS 225/2024](estadual/res-tce-ms-225-2024.md) | e-Sfinge, remessa ao TCE-MS | alterada | `sempre` | **pendente** |
| [OTJ TCE-MS 3/2026](estadual/otj-tce-ms-3-2026.md) | obras rodoviárias | vigente | `sempre` | **pendente** |
| [OTJ TCE-MS 7/2026](estadual/otj-tce-ms-7-2026.md) | eventos festivos, inexigibilidade | vigente | `sempre` | **pendente** |
| [Manual do e-Sfinge (TCE-MS)](estadual/manual-e-sfinge.md) | e-Sfinge, ETP, TR, remessa ao TCE-MS | vigente | `sempre` | **pendente** |

### Municipais (Batayporã)

| Norma | Assunto | Situação | Aplica | Conferida em |
|---|---|---|---|---|
| [Decreto Municipal 28/2023](municipal/decreto-28-2023.md) | dispensa de licitação, contratação direta | alterada | `sempre` | **pendente** |
| [Decreto Municipal 83/2023](municipal/decreto-83-2023.md) | agente de contratação, gestão e fiscalização | vigente | `sempre` | **pendente** |
| [Decreto Municipal 84/2023](municipal/decreto-84-2023.md) | ETP | vigente | `sempre` | **pendente** |
| [Decreto Municipal 85/2023](municipal/decreto-85-2023.md) | bens de luxo | vigente | `sempre` | **pendente** |
| [Decreto Municipal 87/2023](municipal/decreto-87-2023.md) | pesquisa de preços | alterada | `sempre` | **pendente** |
| [Decreto Municipal 88/2023](municipal/decreto-88-2023.md) | TR | vigente | `sempre` | **pendente** |
| [Decreto Municipal 89/2023](municipal/decreto-89-2023.md) | registro de preços | vigente | `registro_de_precos` | **pendente** |
| [Decreto Municipal 43/2024](municipal/decreto-43-2024.md) | leilão | vigente | `sempre` | **pendente** |
| [Decreto Municipal 56/2024](municipal/decreto-56-2024.md) | dispensa de licitação, contratação direta | vigente | `sempre` | **pendente** |
| [Decreto Municipal 57/2024](municipal/decreto-57-2024.md) | pesquisa de preços | vigente | `sempre` | **pendente** |
| [Decreto Municipal 82/2024](municipal/decreto-82-2024.md) | recebimento do objeto | vigente | `sempre` | **pendente** |
| [Decreto Municipal 77/2025](municipal/decreto-77-2025.md) | credenciamento | vigente | `sempre` | **pendente** |
| [Decreto Municipal 79/2025](municipal/decreto-79-2025.md) | ME e EPP, preferência local e regional | vigente | `sempre` | **pendente** |
| [Decreto Municipal 54/2026](municipal/decreto-54-2026.md) | pregão, concorrência | vigente | `sempre` | **pendente** |
| [Decreto Municipal 55/2026](municipal/decreto-55-2026.md) | sanções administrativas | vigente | `sempre` | **pendente** |
| [Decreto Municipal 70/2026](municipal/decreto-70-2026.md) | plano de contratações anual | vigente | `sempre` | **pendente** |
| [Decreto Municipal 97/2026](municipal/decreto-97-2026.md) | pequenas compras | vigente | `sempre` | **pendente** |
<!-- /indice -->

**Aplica** diz quando a norma vale para o município:

| Valor | Significado |
|---|---|
| `sempre` | Obriga o município, qualquer que seja a origem do recurso, nas contratações de que a norma trata |
| `recurso_federal` | Obrigatória quando a contratação usa transferência voluntária da União. Nos outros casos, o município pode adotá-la (Lei 14.133/2021, art. 187) e a segue no que não regulamentou (Decreto Municipal 84/2023, art. 16) |
| `registro_de_precos` | Vale só para registro de preços |
| `referencia` | Consulta; não obriga o município |

## Como citar um artigo

Cada artigo tem um endereço fixo: `federal/lei-14133-2021.md#art-18`, `#art-44-a`. No manual do e-Sfinge, a marca é o
assunto ou a regra: `estadual/manual-e-sfinge.md#con268`.

## Norma nova

1. Criar `<tipo>-<número>-<ano>.md` em `federal/`, `estadual/` ou `municipal/`, com a ficha:

   ```yaml
   ---
   norma: Decreto Municipal 88/2023
   ementa: Texto da ementa, como publicado.
   assunto: [TR]
   situacao: vigente
   aplica: sempre
   fonte: https://endereço-da-publicação-oficial
   importada_em: 2026-12-14
   conferida_em:
   conferida_por:
   ---
   ```

   `situacao` pode ser `vigente`, `alterada` (vigente, com mudanças incluídas no texto ou avisadas no artigo) ou
   `revogada`. Se a própria norma pulou um número de artigo, informe `artigos_ausentes: [29]`.
   Se o arquivo tem só uma parte da norma, diga qual em `trecho`.

2. Colar o texto, com uma marca antes de cada artigo:

   ```markdown
   <a id="art-7"></a>
   **Art. 7º** Texto do artigo.
   ```

3. Conferir e atualizar o índice:

   ```bash
   python3 ferramentas/validar.py
   ```

Norma revogada **não é apagada**: mude `situacao` para `revogada`, porque processos antigos continuam citando.

## Norma que mudou

As normas do índice são baixadas de novo com:

```bash
pip install lxml==6.2.1 && python3 ferramentas/importar.py
```

A Lei 14.133/2021 vem do texto atualizado da Câmara dos Deputados; as instruções normativas, do Compras.gov.br;
os decretos municipais, do portal Legislação Municipal.
O `git diff` mostra o que mudou.

Os atos do TCE-MS vêm da busca do site do Tribunal, sem biblioteca extra:

```bash
python3 ferramentas/importar_tce.py
```

O mesmo comando avisa quando um trecho de [estadual/manual-e-sfinge.md](estadual/manual-e-sfinge.md) deixa de existir no
manual publicado. Esse arquivo é atualizado à mão; convém conferir a cada exercício.

## Revisão e versões

- Toda mudança entra por pull request, com revisão do jurídico.
- Quem revisa preenche `conferida_em` e `conferida_por` (o setor, não o nome da pessoa).
- Depois da revisão, marcar uma versão `AAAA.MM` (ex.: `2026.12`). As ferramentas usam uma versão fixa.
- Este repositório só recebe normas: nada de documentos de processos, dados pessoais ou informações internas.

Textos de leis, decretos e demais atos oficiais não têm proteção de direito autoral (Lei 9.610/1998, art. 8º, IV).
