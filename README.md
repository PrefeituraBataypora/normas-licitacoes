# Normas de licitações e compras públicas

Textos da Lei 14.133/2021 e das normas que a complementam, em Markdown, para consulta, comparação entre
versões e uso por ferramentas de conferência de ETP e TR.

> **Não substitui a publicação oficial.** Em caso de diferença, vale o Diário Oficial. Norma com conferência
> **pendente** foi importada do site oficial, mas ainda não passou pela revisão jurídica.

## Índice

<!-- indice -->
### Federais

| Norma | Assunto | Situação | Aplica | Conferida em |
|---|---|---|---|---|
| [IN SEGES 58/2022](federal/in-seges-58-2022.md) | ETP | vigente | `recurso_federal` | **pendente** |
| [IN SEGES/ME 65/2021](federal/in-seges-me-65-2021.md) | pesquisa de preços | vigente | `recurso_federal` | **pendente** |
| [IN SEGES/ME 81/2022](federal/in-seges-me-81-2022.md) | TR | vigente | `recurso_federal` | **pendente** |
| [Lei 14.133/2021](federal/lei-14133-2021.md) | licitações, contratos, planejamento, ETP, TR | alterada | `sempre` | **pendente** |
<!-- /indice -->

**Aplica** diz quando a norma vale para o município:

| Valor | Significado |
|---|---|
| `sempre` | Vale para toda contratação |
| `recurso_federal` | Obrigatória quando a contratação usa transferência voluntária da União. Nos outros casos, o município pode adotá-la (Lei 14.133/2021, art. 187) |
| `registro_de_precos` | Vale só para registro de preços |
| `referencia` | Consulta; não obriga o município |

## Como citar um artigo

Cada artigo tem um endereço fixo: `federal/lei-14133-2021.md#art-18`, `#art-44-a`.

## Norma nova

1. Criar `federal/<tipo>-<número>-<ano>.md` ou `municipal/<tipo>-<número>-<ano>.md` com a ficha:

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

   `situacao` pode ser `vigente`, `alterada` (vigente, com mudanças já incluídas no texto) ou `revogada`.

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

As federais do índice são baixadas de novo com:

```bash
pip install lxml==6.2.1 && python3 ferramentas/importar.py
```

A Lei 14.133/2021 vem do texto atualizado da Câmara dos Deputados; as instruções normativas, do Compras.gov.br.
O `git diff` mostra o que mudou.

## Revisão e versões

- Toda mudança entra por pull request, com revisão do jurídico.
- Quem revisa preenche `conferida_em` e `conferida_por` (o setor, não o nome da pessoa).
- Depois da revisão, marcar uma versão `AAAA.MM` (ex.: `2026.12`). As ferramentas usam uma versão fixa.
- Este repositório só recebe normas: nada de documentos de processos, dados pessoais ou informações internas.

Textos de leis, decretos e demais atos oficiais não têm proteção de direito autoral (Lei 9.610/1998, art. 8º, IV).
