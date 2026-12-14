---
norma: Manual do e-Sfinge (TCE-MS)
ementa: Manual Técnico Operacional do e-Sfinge, com os dados, documentos, prazos e conferências automáticas da remessa ao TCE-MS.
assunto: [e-Sfinge, ETP, TR, remessa ao TCE-MS]
situacao: vigente
aplica: sempre
publicacao: portal do e-Sfinge, versão 2 do exercício 2027, atualizada em 04/11/2026
trecho: Atos Jurídicos - licitações, dispensas e inexigibilidades de compras, serviços e tecnologia da informação
observacao: Trechos transcritos. O manual muda várias vezes por ano e tem uma versão por exercício; as notas apontam onde o de 2026 (versão de 02/02/2026) difere.
fonte: https://esfinge-portal.tce.ms.gov.br/assets/genially/manual-tecnico-e-sfinge/manual_base.html
importada_em: 2026-12-14
conferida_em:
conferida_por:
---

# Manual do e-Sfinge (TCE-MS)

> O manual e os quadros integram as diretrizes do e-Sfinge (Resolução TCE-MS 225/2024, art. 2-A).
> Cada trecho abaixo é cópia do manual; o que está em nota, como esta, é explicação deste repositório.

## Licitação: serviço "Pré-publicação de Editais de Licitação"

<a id="licitacao-prazo"></a>
**Prazo.** Prazo de envio: Sempre antes da publicação do Edital no Diário Oficial

<a id="licitacao-valor"></a>
**Valor.** Devem ser enviadas ao e-Sfinge todas as licitações com Valor Total Previsto igual ou superior a R$ 10.000,00 (dez mil reais).

<a id="licitacao-codigo"></a>
**Código de registro.** Para cumprir o disposto no Art. 5º, § 2º da Resolução TCE/MS nº 225/ 2024, o código de registro obtido por meio do cadastro de dados utilizando este serviço é aquele que deve ser incluído nas publicações feitas no Diário Oficial das Unidades Gestoras.

### Documentos exigidos (Quadro 2)

> Para aquisição de bens, prestação de serviços e tecnologia da informação, o ETP e o TR são obrigatórios em
> qualquer valor e enviados **assinados**. Também são obrigatórios o edital e a minuta do contrato; em tecnologia da
> informação, o documento de formalização da demanda; em compras e serviços acima de R$ 1.430.000,00, o orçamento estimado.

<a id="licitacao-etp"></a>
**ETP.** Documento que fundamente a necessidade de contratação, as possíveis soluções encontradas e a escolha motivada da solução que será licitada, a determinação do quantitativo licitado e que caracterize o interesse público envolvido, atendendo aos elementos dispostos no art. 18, §1º, da Lei nº 14.133, de 2021.

**Faixa de valor e assinatura.** art. 18, §1º, da Lei nº 14.133, de 2021. | Todos. | Sim

<a id="licitacao-tr"></a>
**TR.** Termo de Referência, com todas as especificações e normas de execução pertinentes ao objeto da licitação, quando for o caso. Segundo arts. 6º, inc. XXIII, e 18, inc. II, da Lei 14.133/2021.

**Faixa de valor e assinatura.** arts. 6º, inc. XXIII, e 18, inc. II, da Lei 14.133/2021. | Todos. | Sim

> Nas duas faixas, "Todos" é a faixa de valor e "Sim" é a exigência de assinatura.

## Dispensa e inexigibilidade: serviço "Contratações e Compras Diretas"

<a id="direta-prazo"></a>
**Prazo.** Prazo de envio: No dia em que a autoridade competente autorizar a contratação direta (art. 72, inc. VIII, da Lei 14.133/21) ou no dia da publicação, caso a publicação ocorra em dia posterior ao da autorização de contratação.

<a id="direta-valor"></a>
**Valor.** Devem ser enviadas ao e-Sfinge todas as dispensas e inexigibilidades, independentemente do valor.

### Documentos exigidos (Quadro 3)

> Em compras e serviços, o ETP e o TR são pedidos acima de **R$ 176.000,00**; em tecnologia da informação, em qualquer
> valor. Na dispensa comum e no registro de preços, só quando a elaboração for obrigatória, conforme a
> [planilha do Quadro 3](https://sip-barramento.tce.ms.gov.br/public/Links/35/quadro3xlsx-7a0dce.xlsx) ligada ao manual.

<a id="direta-tr"></a>
**TR.** Documento que explicite todas as características necessárias do objeto a ser contratado, com i) descrição; ii) quantidade; iii) valor individual; iv) valor total (quantidade x valor individual); e v) valor total do certame (soma dos valores totais de cada item). Segundo art. 72, inc. I, da Lei 14.133/2021.

## Conferências automáticas

<a id="con266"></a>
**CON266.** Verifica se todos os arquivos foram enviados de acordo com as regras estabelecidas nos Quadros 2 e 3 para os serviços de Compras Diretas: Dispensa e Inexigibilidade de Licitação e Pré-publicação de Editais.

> Impede o envio. Inclui a falta de arquivo obrigatório e a falta de assinatura.

<a id="con268"></a>
**CON268.** Verifica se a soma do(s) valor(es) do(s) campo(s) Valor Orçado Item multiplicado pela Quantidade do Item Licitado é igual ao Valor Total Previsto. Obs.: Valor total previsto de até R$ 100.000,00: tolerância fixa de R$ 1,00; Valor total previsto entre R$ 100.000,01 e R$ 10.000.000,00, tolerância de 0,1%; e Valor total previsto superior a R$ 10.000,000,00, tolerância de 0,01%.

> Impede o envio no manual de 2027. No de 2026 é só alerta e não há tolerância escrita. O último valor está
> grafado assim no manual; pelo sentido, é R$ 10.000.000,00.

<a id="con271"></a>
**CON271.** Caso o Valor do campo "Quantidade do Item Contratado" (Contrato) for superior ao valor do campo "Quantidade do Item Licitado" (Item de Licitação - Pré-publicação).

> Alerta. Não se aplica a registro de preços nem a adesão a ata.
