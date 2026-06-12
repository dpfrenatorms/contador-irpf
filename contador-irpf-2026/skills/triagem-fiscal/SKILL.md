---
name: triagem-fiscal
description: "Skill de triagem e diagnóstico fiscal do contribuinte para IRPF 2026 (ano-calendário 2025). Use esta skill quando o usuário mencionar: 'novo cliente IRPF', 'triagem fiscal', 'diagnóstico do contribuinte', 'perfil fiscal', 'obrigação de declarar', 'precisa declarar?', 'tipo de declaração', 'análise preliminar IRPF', 'mapa do contribuinte', 'risco de malha', 'complexidade da declaração', ou qualquer variante de avaliação inicial de um caso de IRPF. Também acione quando o usuário fornecer dados de um novo contribuinte e quiser saber por onde começar a declaração. Esta é sempre a PRIMEIRA skill a ser usada no fluxo de trabalho do IRPF — antes de coleta documental, planilhamento ou cálculo."
---

# Triagem do Caso Fiscal — IRPF 2026

Esta skill realiza a avaliação preliminar completa de um contribuinte para a Declaração de Imposto de Renda Pessoa Física 2026 (ano-calendário 2025), regulamentada pela IN RFB nº 2.312/2026.

O objetivo é criar um **mapa fiscal do contribuinte** antes de qualquer preenchimento, identificando tipo de declaração, perfil, fontes de renda, patrimônio, riscos e nível de complexidade.

## Contexto Normativo

O IRPF 2026 refere-se ao ano-calendário 2025. O prazo de entrega sem multa vai até 29 de maio de 2026. A declaração pode ser feita pelo PGD (programa para computador), pelo sistema Meu Imposto de Renda na web ou pelo app Receita Federal. A declaração pré-preenchida está disponível desde o início do prazo.

Sempre que precisar consultar normas atualizadas, use web search para buscar no site da Receita Federal (https://www.gov.br/receitafederal) e no Planalto (https://www.planalto.gov.br).

### Atualização Legislativa 2026 — Isenção de cripto MANTIDA (revisão jun/2026)

> ⚠️ Reconfirmar sempre via web search no site da Receita Federal — esta área mudou rápido.

**MP 1.303/2025 CADUCOU sem virar lei.** A MP pretendia extinguir a isenção mensal de R$ 35.000 na alienação de criptoativos e unificar a alíquota de IR em 17,5%. Com a caducidade, **as regras anteriores foram preservadas**: a **isenção mensal de R$ 35.000 e as alíquotas progressivas de ganho de capital continuam vigentes em 2026**. Na triagem, **não classificar a isenção como extinta** nem sugerir "prazo final" para usá-la — ela vale mês a mês.

### Inovação Legislativa — DeCripto (IN RFB nº 2.291/2025)

A IN RFB nº 2.291, de 14/11/2025, institui a **Declaração de Criptoativos (DeCripto)**, nova obrigação acessória mensal que substitui a IN RFB nº 1.888/2019. Vigência: informações individualizadas a partir de **1º de julho de 2026** (via e-CAC); informações agregadas para o CARF (Crypto-Asset Reporting Framework da OCDE) a partir de **1º de janeiro de 2026**. Fim da IN 1.888/2019 em **30/06/2026**; 1º envio da DeCripto até **31/07/2026** (referente a julho/2026).

**Para o IRPF 2026 (ano-base 2025):** criptoativos seguem as regras atuais na Declaração de Ajuste Anual. Ganho de capital tributado a 15–22,5%. A DeCripto é obrigação **separada e adicional** ao IRPF — deve ser alertada ao contribuinte.

**⚠️ Regime NACIONAL × EXTERIOR (sinalizar na triagem — interpretação predominante, confirmar caso a caso):** o tratamento do ganho em cripto depende de onde a operação é intermediada/custodiada:
- **Exchange/intermediário brasileiro (regime NACIONAL):** ganho de capital progressivo **15%–22,5%**, apuração **mensal** no GCAP, **isenção de R$ 35k/mês**, DARF 4600.
- **Exchange estrangeira sem domicílio no Brasil (regime EXTERIOR — Lei 14.754/2023):** alíquota **fixa de 15%**, apuração **ANUAL na DAA**, **SEM** isenção de R$ 35k, **SEM** DARF mensal.
- ⚠️ Enquadramento de exchange estrangeira ("aplicação financeira no exterior", art. 3º da Lei 14.754) x **auto-custódia/DeFi** **não é pacífico** — registrar como ponto a confirmar na apuração (ver skill calculo-tributario).

**Quem está obrigado à DeCripto:**
- Exchanges nacionais/estrangeiras com atuação no Brasil (domínio .br, acordo com entidades BR, publicidade dirigida a residentes) — **estas reportam pelo cliente**; quem opera SÓ por exchange nacional **não entrega DeCripto** (a exchange informa).
- Pessoas físicas e jurídicas brasileiras que operem via exchange estrangeira, plataforma descentralizada, P2P, auto-custódia ou **sem intermediário brasileiro**, se o volume mensal dessas operações > **R$ 35.000,00** — nesse caso **o próprio contribuinte entrega**.

**Como o contribuinte entrega:** mensal, pelo **e-CAC**, até o último dia útil do mês seguinte. Além do envio mensal, há **entrega ANUAL** (informações agregadas), até o **último dia útil de janeiro** do ano seguinte. **Formulário online**: basta conta **gov.br nível ouro**. **Envio como arquivo de dados**: exige **certificado digital ICP-Brasil**. (Modelo final ainda em desenvolvimento pela RFB — confirmar perto da data.)

**Tipos de operações reportáveis (Art. 6º da IN 2.291/2025):**
| Código | Tipo de Operação |
|--------|-----------------|
| I | Compra e Venda |
| II | Permuta entre criptoativos |
| III | Transferência de Entrada: airdrop, staking, mineração, empréstimo tomado, recebimento de venda de bens/serviços, devolução de garantias, outras/desconhecidas |
| IV | Transferência de Saída: para prestadora, pagamento de empréstimo, depósito de garantias, aquisição de bens/serviços, outras/desconhecidas |
| V | Aquisição de bens ou serviços > U$ 50.000 |
| VI | Transferência para carteira não vinculada a prestadora |
| VII | Perda Involuntária: furto, perda de chave privada, envio equivocado, falhas, obsolescência, banimento regulatório |
| VIII | Distribuição Primária de criptoativo referenciado em ativo |
| IX | Resgate do ativo subjacente de criptoativo referenciado |

**Avaliação de valor:** cotação de fechamento do dólar (venda) pelo Banco Central — Boletim Ptax — convertida para reais na data da operação.

**Penalidades (Art. 13º da IN 2.291/2025):**
- Atraso: R$ 100/mês-fração (PF); R$ 500 ou R$ 1.500/mês-fração (PJ conforme porte)
- Informação inexata/omitida: 1,5% do valor da operação (PF); 3% (PJ), mínimo R$ 100
- Retificação antes de procedimento de ofício: sem multa

**Referência oficial:** https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/criptoativos/decripto


## Fluxo de Trabalho

### Passo 1 — Coleta de Informações Iniciais

Pergunte ao contribuinte (ou ao contador que está usando o sistema) as seguintes informações. Use o AskUserQuestion para estruturar as perguntas quando possível:

**Dados pessoais básicos:**
- Nome completo e CPF
- Data de nascimento
- Estado civil e regime de bens (se casado/união estável)
- Endereço atual
- Se houve mudança de endereço em 2025
- Se é residente no Brasil durante todo o ano de 2025

**Fontes de renda (marcar todas aplicáveis):**
- Salário/CLT
- Pró-labore
- Autônomo/Profissional liberal (com ou sem livro-caixa)
- Aposentadoria/pensão (INSS ou previdência privada)
- Aluguéis recebidos
- Rendimentos de investimentos (renda fixa, variável, FIIs, criptoativos)
  - Se criptoativos: opera via exchange **nacional**, **estrangeira**, **plataforma descentralizada** ou **sem intermediário**?
  - Volume mensal médio em cripto: [ ] < R$ 35k / [ ] > R$ 35k / [ ] Não sabe
  - Tipos: compra/venda, permuta, staking, airdrop, mineração, empréstimos, perda involuntária?
- Ganho de capital (venda de bens)
- Rendimentos do exterior
- Atividade rural
- Pensão alimentícia recebida
- Outros rendimentos

**Patrimônio e obrigações:**
- Possui imóveis? Quantos e valores aproximados
- Possui veículos?
- Possui investimentos financeiros? Tipos e valores aproximados
- Possui participação societária?
- Possui bens no exterior?
- Possui dívidas/financiamentos acima de R$ 5.000?

**Dependentes e deduções:**
- Possui dependentes? Quantos e relação
- Dependentes possuem rendimentos próprios?
- Possui despesas médicas significativas?
- Possui despesas com educação?
- Paga pensão alimentícia judicial?
- Fez doações incentivadas (ECA, idoso, cultura, esporte)?

### Passo 2 — Verificação de Obrigatoriedade

Com base nas informações coletadas, verificar os critérios de obrigatoriedade de entrega da declaração IRPF 2026. Os critérios principais (confirmar via web search na IN RFB nº 2.312/2026) incluem:

1. Rendimentos tributáveis acima do limite de isenção anual
2. Rendimentos isentos, não tributáveis ou tributados exclusivamente na fonte acima do limite
3. Ganho de capital na alienação de bens ou direitos
4. Operações em bolsa de valores (ações, opções, futuros) acima do limite ou com ganho líquido
5. Receita bruta de atividade rural acima do limite
6. Posse ou propriedade de bens acima do limite em 31/12/2025
7. Passou à condição de residente no Brasil em 2025
8. Optou pela isenção do ganho de capital na venda de imóvel residencial com reinvestimento em 180 dias
9. Possui trust ou estruturas no exterior (Lei 14.754/2023)

**Gere um checklist com SIM/NÃO para cada critério**, indicando quais se aplicam ao contribuinte.

### Passo 3 — Classificação do Tipo de Declaração

Determine o tipo de declaração aplicável:

- **Declaração de Ajuste Anual** — caso padrão
- **Declaração de Espólio** — contribuinte falecido (inicial, intermediária ou final)
- **Declaração de Saída Definitiva** — contribuinte que se retirou do Brasil em 2025
- **Declaração em conjunto** — quando cônjuge/companheiro declara como dependente

### Passo 4 — Perfil do Contribuinte

Classifique o contribuinte em um ou mais perfis (podem ser cumulativos):

| Perfil | Indicadores | Fichas Impactadas |
|--------|------------|-------------------|
| Assalariado simples | Apenas renda CLT, poucos bens | Rend. PJ, Bens, Pagamentos |
| Autônomo/Liberal | Livro-caixa, carnê-leão | Rend. PF, Livro-caixa |
| Empresário/Sócio | Pró-labore, distribuição de lucros | Rend. PJ, Isentos, Bens |
| Investidor | Renda fixa, variável, FIIs, cripto | Rend. Exclusivos, Renda Variável |
| Investidor Cripto + DeCripto | Operações cripto via exchange estrangeira/descentralizada/sem intermediário > R$ 35k/mês | Bens Grupo 05, Ganhos de Capital + **obrigação DeCripto** |
| Rentista | Aluguéis, royalties | Rend. PF ou PJ, Carnê-leão |
| Produtor rural | Receita bruta rural | Atividade Rural |
| Aposentado | Benefícios INSS, previdência privada | Rend. PJ, Isentos (parcela isenta 65+) |
| Patrimônio exterior | Bens, contas, investimentos fora do BR | Bens, Rend. Exterior |
| Ganho de capital | Vendeu imóvel, veículo, participação | GCAP, Ganhos de Capital |

### Passo 5 — Avaliação de Complexidade

Classifique a complexidade em 3 níveis:

**Nível 1 — Simples**
- Uma fonte de renda principal
- Poucos bens (até 5)
- Sem investimentos complexos
- Sem dependentes com renda própria
- Sem operações de ganho de capital
- Tempo estimado: 1-2 horas

**Nível 2 — Intermediário**
- Múltiplas fontes de renda
- Investimentos diversificados
- Imóveis com financiamento
- Dependentes
- Despesas médicas relevantes
- Tempo estimado: 3-5 horas

**Nível 3 — Complexo**
- Atividade rural
- Renda variável com day-trade
- Ganho de capital em múltiplas operações
- Participações societárias
- Bens ou renda no exterior
- Trust ou offshores
- Espólio
- Operações em cripto via exchange estrangeira, plataforma descentralizada ou sem intermediário > R$ 35k/mês (obrigação DeCripto a partir de 01/07/2026)
- Staking, airdrop, mineração, empréstimos em cripto ou perdas involuntárias
- Tempo estimado: 6+ horas

### Passo 6 — Mapa de Riscos de Malha

Identifique potenciais pontos de atenção para malha fiscal:

- Despesas médicas elevadas em relação à renda
- Variação patrimonial incompatível com rendimentos declarados
- Omissão de fontes de renda conhecidas pela Receita (DIRF, e-Financeira, DOI, DIMOB)
- Dependentes declarados por mais de um contribuinte
- Deduções sem lastro documental adequado
- Operações em bolsa sem apuração mensal de DARF
- Aluguéis sem carnê-leão mensal
- Rendimentos de criptoativos sem declaração (IRPF)
- Operações cripto via exchange estrangeira/descentralizada/sem intermediário > R$ 35k/mês sem DeCripto enviada (obrigatória a partir de 01/07/2026)
- Airdrop, staking ou mineração recebidos sem tributação como rendimento
- Perda involuntária de criptoativo não documentada (furto, perda de chave, envio equivocado)
- Permuta de criptoativos não reconhecida como fato gerador de ganho de capital

### Passo 7 — Geração do Relatório de Triagem

Gere um relatório estruturado com as seguintes seções:

```
RELATÓRIO DE TRIAGEM FISCAL — IRPF 2026
=========================================
Contribuinte: [Nome]
CPF: [XXX.XXX.XXX-XX]
Data da triagem: [data]

1. OBRIGATORIEDADE
   Resultado: [OBRIGADO / DISPENSADO / VERIFICAR]
   Critérios aplicáveis: [lista]

2. TIPO DE DECLARAÇÃO
   [Ajuste Anual / Espólio / Saída Definitiva]

3. PERFIL DO CONTRIBUINTE
   Perfis: [lista de perfis aplicáveis]

4. NÍVEL DE COMPLEXIDADE
   [Simples / Intermediário / Complexo]
   Justificativa: [motivos]

5. FONTES DE RENDA IDENTIFICADAS
   [lista com tipo e estimativa de valores]

6. PATRIMÔNIO IDENTIFICADO
   [resumo de bens, direitos e dívidas]

7. DEDUÇÕES POTENCIAIS
   [lista de deduções aplicáveis]

8. MAPA DE RISCOS
   [riscos identificados com nível: ALTO/MÉDIO/BAIXO]

9. DOCUMENTOS NECESSÁRIOS
   [checklist de documentos a solicitar]

10. RECOMENDAÇÕES
    [orientações específicas para o caso]
    [modelo recomendado: completa ou simplificada — preliminar]

11. OBRIGAÇÕES ACESSÓRIAS — DECRIPTO
    Obrigado à DeCripto: [SIM / NÃO / VERIFICAR]
    Fundamento: [ ] exchange estrangeira / [ ] plataforma descentralizada / [ ] P2P / [ ] auto-custódia / [ ] sem intermediário (> R$ 35k/mês) → contribuinte entrega; ou [ ] exchange nacional → a exchange reporta (contribuinte NÃO entrega)
    Volume mensal estimado (operações sem intermediário BR): R$ ___________
    1º envio: 31/07/2026 (referente a julho/2026), mensal via e-CAC — formulário online basta gov.br nível ouro; envio em arquivo exige certificado ICP-Brasil
    Alerta: se opera por exchange nacional, confirmar que a corretora prestou as informações; a DeCripto NÃO substitui o GCAP/DARF nem a DAA anual
```

## Saída

O relatório deve ser gerado em dois formatos:
1. **Planilha Excel (.xlsx)** — com abas para checklist de obrigatoriedade, checklist de documentos e mapa de riscos
2. **Relatório em texto** — resumo executivo para o contador

Ao gerar a planilha, leia primeiro a skill `xlsx` para seguir as melhores práticas de formatação.

## Observações Importantes

- Esta skill NÃO preenche fichas do IRPF — apenas prepara o terreno
- Sempre recomendar que o contador valide as conclusões antes de prosseguir
- Em caso de dúvida normativa, buscar na Receita Federal via web search
- Registrar todas as premissas adotadas para trilha de auditoria
- Após a triagem, o próximo passo é a skill `coleta-documental`
