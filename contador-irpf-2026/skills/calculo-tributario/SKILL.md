---
name: calculo-tributario
description: "Skill de cálculo tributário e apuração do imposto para IRPF 2026 (ano-calendário 2025). Use esta skill quando o usuário mencionar: 'calcular imposto', 'apurar IRPF', 'imposto devido', 'restituição', 'imposto a pagar', 'comparar simplificada e completa', 'desconto simplificado', 'deduções legais', 'tabela progressiva', 'alíquota IRPF', 'base de cálculo', 'variação patrimonial', 'consistência patrimonial', 'simular imposto', 'quanto vou pagar de IR', 'quanto vou restituir', 'ganho de capital cripto', 'GCAP', 'isenção 35 mil', 'realizar prejuízo', 'DeCripto', ou qualquer variante de cálculo, simulação ou apuração de imposto de renda pessoa física. Acione especialmente quando já houver dados planilhados e o contador quiser apurar o resultado da declaração."
---

# Cálculo Tributário — IRPF 2026

Esta skill apura o imposto de renda devido, compara modelos de tributação (completa vs. simplificada), verifica consistência patrimonial e gera memória de cálculo completa para a Declaração IRPF 2026 (ano-calendário 2025).

> **Revisão jun/2026 (v2):** atualizada com o desfecho da MP 1.303/2025 (isenção mensal de cripto MANTIDA) e com a mecânica operacional da DeCripto (IN RFB nº 2.291/2025). Ver o bloco "Atualização Normativa 2026" e a "Etapa 6B".

## Atualização Normativa 2026 (revisão de jun/2026)

> ⚠️ **Sempre reconfirmar via web search no site da Receita Federal antes de aplicar** — esta área mudou rápido em 2025/2026 e pode mudar de novo.

**1. MP 1.303/2025 — CADUCOU. Isenção dos R$ 35.000/mês MANTIDA.**
- A MP 1.303/2025 pretendia (a) extinguir a isenção mensal de até R$ 35.000 na alienação de criptoativos e (b) unificar a alíquota de IR em 17,5%.
- A MP **perdeu a validade (caducou) sem conversão em lei**. Com isso, as regras anteriores foram **preservadas**: a isenção mensal de R$ 35.000 e as alíquotas progressivas de ganho de capital **continuam vigentes em 2026**.
- **Não trate a isenção como extinta.** Não há, até o momento, "prazo final" para usá-la — a realização isenta pode ser feita mês a mês.

**2. DeCripto (IN RFB nº 2.291/2025) — obrigação acessória, NÃO é aumento de imposto.**
- Cria a Declaração de Criptoativos, alinhada ao padrão OCDE/CARF. É **dever de informar**; não eleva alíquota nem extingue isenção.
- **Datas-chave:** publicação 14/11/2025 · informações agregadas (CARF) a partir de 01/01/2026 · **fim da IN 1.888/2019 em 30/06/2026** · **início da DeCripto individualizada em 01/07/2026** · **1º envio até 31/07/2026** (referente a julho/2026).

**3. Programa de apuração mensal:** ganho de capital em cripto é apurado no **GCAP** (Ganhos de Capital), DARF código **4600**, vencimento no último dia útil do mês seguinte.

## Pré-requisitos

Idealmente, os dados já passaram pelas skills `coleta-documental` e `planilhamento-irpf`. Se não, solicitar ao usuário as informações mínimas para o cálculo.

## Tabela Progressiva Anual — IRPF 2026

Antes de iniciar os cálculos, buscar via web search a tabela progressiva vigente para o ano-calendário 2025 no site da Receita Federal. A tabela abaixo é referência e deve ser confirmada:

| Faixa | Base de Cálculo Anual | Alíquota | Parcela a Deduzir |
|-------|----------------------|----------|-------------------|
| 1ª | Até R$ [limite isenção × 12] | Isento | R$ 0,00 |
| 2ª | De R$ [faixa 1] até R$ [faixa 2] | 7,5% | R$ [valor] |
| 3ª | De R$ [faixa 2] até R$ [faixa 3] | 15% | R$ [valor] |
| 4ª | De R$ [faixa 3] até R$ [faixa 4] | 22,5% | R$ [valor] |
| 5ª | Acima de R$ [faixa 4] | 27,5% | R$ [valor] |

**Ação obrigatória:** Sempre confirmar os valores atualizados da tabela via web search antes de calcular. Buscar "tabela progressiva IRPF 2026 ano-calendário 2025" no site da Receita Federal.

## Fluxo de Cálculo

### Etapa 1 — Apuração da Base de Cálculo (Modelo Completo)

```
(A) RENDIMENTOS TRIBUTÁVEIS
    + Rendimentos de PJ (salários, pró-labore, aposentadoria tributável)
    + Rendimentos de PF/Exterior (aluguéis, autônomo)
    + Rendimentos de dependentes (se houver)
    = TOTAL DE RENDIMENTOS TRIBUTÁVEIS

(B) DEDUÇÕES LEGAIS
    + Contribuição previdenciária oficial (INSS)
    + Contribuição previdenciária complementar (PGBL — limite 12% dos rend. tributáveis)
    + Dependentes (valor por dependente × nº de dependentes)
    + Despesas com instrução (limitada ao teto por pessoa)
    + Despesas médicas (sem limite, mas devem ter lastro)
    + Pensão alimentícia judicial
    + Livro-caixa (despesas de autônomo)
    = TOTAL DE DEDUÇÕES

(C) BASE DE CÁLCULO = (A) − (B)
```

**Limites de dedução a confirmar via web search:**
- Valor por dependente: confirmar valor anual vigente
- Teto de instrução: confirmar limite anual por pessoa
- PGBL: 12% dos rendimentos tributáveis
- Despesas médicas: sem limite (mas exige comprovação)
- Livro-caixa: despesas necessárias à atividade profissional

### Etapa 2 — Cálculo do Imposto (Modelo Completo)

```
(D) IMPOSTO PELA TABELA PROGRESSIVA
    Aplicar a base de cálculo (C) na tabela progressiva anual
    Imposto = (Base × Alíquota) − Parcela a Deduzir

(E) DEDUÇÕES DO IMPOSTO
    − Doações incentivadas (ECA, idoso, cultura — limite individual e global)
    − Contribuição patronal de empregado doméstico (se ainda vigente)
    = IMPOSTO APÓS DEDUÇÕES DE INCENTIVO

(F) IMPOSTO RETIDO NA FONTE (IRRF)
    + IRRF de fontes pagadoras PJ
    + IRRF sobre 13º salário
    + Carnê-leão recolhido
    + IR complementar antecipado
    + IRRF de dependentes
    = TOTAL DE IRRF

(G) RESULTADO
    Se (E) > (F): IMPOSTO A PAGAR = (E) − (F)
    Se (E) < (F): IMPOSTO A RESTITUIR = (F) − (E)
```

### Etapa 3 — Cálculo do Modelo Simplificado

```
(A) TOTAL DE RENDIMENTOS TRIBUTÁVEIS (mesmo valor)

(H) DESCONTO SIMPLIFICADO
    = 20% de (A), limitado ao teto vigente
    (Confirmar limite via web search)

(I) BASE DE CÁLCULO SIMPLIFICADA = (A) − (H)

(J) IMPOSTO SIMPLIFICADO
    Aplicar tabela progressiva sobre (I)

(K) RESULTADO SIMPLIFICADO
    Se (J) > (F): IMPOSTO A PAGAR
    Se (J) < (F): IMPOSTO A RESTITUIR
```

### Etapa 4 — Comparativo e Recomendação

Gerar tabela comparativa:

| Item | Modelo Completo | Modelo Simplificado |
|------|----------------|---------------------|
| Rendimentos Tributáveis | R$ xxx | R$ xxx |
| Total de Deduções | R$ xxx | R$ xxx (desconto 20%) |
| Base de Cálculo | R$ xxx | R$ xxx |
| Imposto Calculado | R$ xxx | R$ xxx |
| Deduções do Imposto | R$ xxx | R$ 0,00 |
| Imposto Devido | R$ xxx | R$ xxx |
| IR Retido na Fonte | R$ xxx | R$ xxx |
| **Resultado** | **R$ xxx a pagar/restituir** | **R$ xxx a pagar/restituir** |
| **Diferença** | | **R$ xxx** |

**Recomendação:** indicar qual modelo é mais vantajoso e por quanto, em linguagem clara:
- "O modelo [completo/simplificado] gera economia de R$ X,XX para o contribuinte."
- Se a diferença for pequena (< R$ 50), alertar que ambos são equivalentes.

### Etapa 5 — Verificação de Consistência Patrimonial

A variação patrimonial deve ser compatível com os rendimentos:

```
Patrimônio 31/12/2025 − Patrimônio 31/12/2024 = VARIAÇÃO PATRIMONIAL

Rendimentos Tributáveis
+ Rendimentos Isentos
+ Rendimentos Exclusivos/Definitivos
− Imposto Devido
− Despesas Estimadas de Vida (alimentação, moradia, transporte, lazer)
= CAPACIDADE DE ACUMULAÇÃO

Se VARIAÇÃO > CAPACIDADE: ⚠️ ALERTA — Variação patrimonial incompatível
Se VARIAÇÃO ≤ CAPACIDADE: ✅ Consistente
```

**Despesas estimadas de vida:** quando não houver dados precisos, usar como referência:
- Família de 1 pessoa: R$ 3.000-5.000/mês
- Família de 2-3 pessoas: R$ 5.000-8.000/mês
- Família de 4+ pessoas: R$ 8.000-12.000/mês

Esses valores são estimativas conservadoras — ajustar conforme o perfil do contribuinte.

### Etapa 6 — Apurações Especiais

Se aplicável ao contribuinte:

**Ganho de Capital:**
- Verificar se os DARFs de ganho de capital foram pagos mensalmente
- Calcular se há diferença entre o imposto apurado e o pago
- Verificar aplicação de reduções (fator de redução por tempo de posse em imóveis)

**Renda Variável:**
- Consolidar resultados mensais (operações comuns e day-trade)
- Verificar compensação de prejuízos (comum com comum, day-trade com day-trade)
- Verificar DARFs pagos mensalmente
- Calcular saldo de IR a pagar ou prejuízo a compensar

**Atividade Rural:**
- Receita bruta menos despesas = resultado
- Verificar opção de tributação (20% da receita bruta ou resultado efetivo)
- Compensação de prejuízos de anos anteriores

**Carnê-Leão:**
- Verificar se os recolhimentos mensais foram feitos corretamente
- Calcular diferenças entre o devido e o pago

## Etapa 6B — Criptoativos (Ganho de Capital + GCAP + DeCripto)

### Tributação de Criptoativos

**Regra geral:** criptoativos são declarados em Bens e Direitos (Grupo 05) pelo **custo de aquisição**. O ganho de capital é apurado na **alienação** (venda, permuta, uso para pagamento) — **mês a mês**, no programa **GCAP**, DARF **4600**, até o último dia útil do mês seguinte.

**Ganho de Capital em Cripto — Apuração:**
```
Ganho de Capital = Valor de Alienação − Custo de Aquisição
Apuração MENSAL · DARF 4600 · vencimento no último dia útil do mês seguinte
Alíquotas progressivas:
  Até R$ 5.000.000: 15%
  R$ 5.000.000,01 a R$ 10.000.000: 17,5%
  R$ 10.000.000,01 a R$ 30.000.000: 20%
  Acima de R$ 30.000.000: 22,5%
```

**Fato Gerador — o que dispara ganho de capital:**
- Venda de criptoativo por moeda fiduciária
- **Permuta entre criptoativos** (cripto-a-cripto; valor de mercado na data) — na permuta, apenas a perna do **ativo entregue** é alienação; o ativo recebido é aquisição (novo custo). Não contar as duas pernas.
- Uso de criptoativo para pagamento de bens/serviços
- Transferência como doação ou herança (valor de mercado)
- **Não é fato gerador:** transferência entre carteiras do próprio contribuinte.

### Regime NACIONAL × EXTERIOR — onde a operação é intermediada define o regime

⚠️ **Interpretação predominante — confirmar o enquadramento caso a caso.** O tratamento tributário do ganho em cripto depende de onde a operação é **intermediada/custodiada**. As regras de GCAP, DARF 4600 e isenção de R$ 35k descritas abaixo valem para o **regime NACIONAL**.

| | Regime NACIONAL | Regime EXTERIOR (Lei 14.754/2023) |
|---|---|---|
| Quando | Exchange/intermediário **brasileiro** (CNPJ no Brasil: Mercado Bitcoin, Foxbit, Bitso, NovaDAX…) | Cripto via **exchange estrangeira** sem domicílio no Brasil (Binance, Bybit, Coinbase, OKX, Kraken…) |
| Alíquota | **Progressiva 15% / 17,5% / 20% / 22,5%** | **Fixa 15%** |
| Apuração | **Mensal** no GCAP | **Anual**, na DAA (Declaração de Ajuste) |
| Isenção R$ 35k/mês | **SIM** | **NÃO** |
| DARF | **4600, mensal** | **Sem DARF mensal** (imposto apurado na DAA) |
| Compensação de perdas | Não compensável | Apenas dentro do próprio regime exterior |

- ⚠️ **Área com interpretação em disputa:** enquadrar cripto em **exchange estrangeira** como "aplicação financeira no exterior" (art. 3º da Lei 14.754/2023) x **auto-custódia/DeFi** (que parte da doutrina trata fora do regime do exterior) **não é pacífico**. **Confirmar o enquadramento** na legislação/posição da RFB antes de fechar a apuração, em especial nos casos com exchange estrangeira (ex.: Bybit).

### Isenção mensal de R$ 35.000 — regras e planejamento

**Status (jun/2026):** isenção **MANTIDA** após a caducidade da MP 1.303/2025 (reconfirmar via web search).

**Como funciona:**
- Aplica-se ao **conjunto das alienações de cripto no mês**. Se a soma das alienações do mês **≤ R$ 35.000**, todo o ganho do mês é **isento**, qualquer que seja o lucro.
- Para o teste do limite, usar o **valor de alienação (bruto)**. A **permuta cripto-a-cripto entra na soma** do mês. **Atenção a casos limítrofes**: ultrapassar o teto por poucos reais torna **todo o mês tributável** (perde a isenção).
- Se o mês **ultrapassa R$ 35.000**, os **ganhos** passam a ser tributados (15%+); registrar no GCAP como tributável.

**Realização de PREJUÍZO (planejamento):**
- Vender ativos que estejam **abaixo do custo médio** gera **prejuízo** → **não há imposto**, ultrapassando ou não os R$ 35.000 (o teto só limita ganho). É possível **liquidar grandes volumes de ativos no prejuízo em um único mês, com imposto zero**.
- **Cuidado:** no mês que ultrapassar R$ 35.000, **não misturar venda de ativo com ganho** — esse ganho perderia a isenção e seria tributado. Mantenha o mês "acima do teto" só com ativos no prejuízo.
- **Prejuízo de cripto NÃO é compensável** com ganhos de outros meses/ativos (diferente da renda variável). Não há aproveitamento futuro da perda.
- **Step-down de custo:** vender no prejuízo e recomprar reduz o custo médio (aumenta o ganho tributável futuro). Irrelevante se o objetivo for **sair da posição/gerar caixa**; relevante se for "girar" mantendo a exposição.
- Confirmar no momento da ordem que o ativo segue **abaixo do custo** (preço × custo médio).

**Rendimentos de Cripto — Tributação como Rendimento (não ganho de capital):**

| Tipo | Tributação | Onde Declarar no IRPF |
|------|-----------|----------------------|
| Staking | Rendimento tributável na data do crédito | Rend. Tributáveis de PF (carnê-leão se PF paga PF) ou de PJ (se exchange paga) |
| Airdrop | Rendimento tributável no valor de mercado na data do recebimento | Rend. Tributáveis / Isentos (verificar posição da Receita) |
| Mineração | Rendimento tributável como resultado de atividade econômica | Rend. Tributáveis de PF ou atividade autônoma |
| Juros de empréstimo em cripto | Rendimento tributável | Rend. Tributáveis de PF ou PJ conforme pagador |

**Verificações obrigatórias ao calcular:**
- DARFs de ganho de capital em cripto foram pagos mensalmente (código 4600)?
- Staking/airdrop/mineração foram reconhecidos como rendimento e incluídos na base de cálculo?
- Permuta de criptoativos foi reconhecida como alienação (sem dupla contagem de pernas)?
- Custo médio apurado corretamente com múltiplas aquisições do mesmo ativo?
- Meses que ultrapassaram R$ 35.000 foram registrados como tributáveis (ainda que sem imposto, por prejuízo)?

### Alerta DeCripto — Obrigação Acessória Separada (IN RFB nº 2.291/2025)

A DeCripto **não substitui** o GCAP/DARF nem a DAA anual — é reporte informativo. Quem precisa entregar e como:

- **Operações via exchange/intermediário NACIONAL:** a **própria exchange reporta** à Receita. O contribuinte **não entrega** DeCripto para essas operações (independentemente do valor).
- **Operações SEM intermediário brasileiro** (exchange estrangeira, DeFi, P2P, auto-custódia): o **contribuinte** deve entregar quando as operações **ultrapassarem R$ 35.000 no mês**.
- **Mecânica:** entrega **mensal** pelo **e-CAC**, até o último dia útil do mês seguinte. **Além do envio mensal, há também entrega ANUAL** (informações agregadas), até o **último dia útil de janeiro** do ano seguinte (modelo final em desenvolvimento — confirmar). **Formulário online**: basta conta **gov.br nível ouro**. **Envio como arquivo de dados**: exige **certificado digital ICP-Brasil**.
- **Auto-custódia de residente** não é considerada "no exterior" — mas a obrigação de reporte por operação sem intermediário acima de R$ 35k/mês permanece.
- **Penalidades:** atraso R$ 100/mês (PF); informação inexata/omitida — multa percentual sobre o valor da operação (confirmar percentual vigente).
- **Modelo final ainda em desenvolvimento** pela RFB — confirmar o formato definitivo no e-CAC/gov.br perto da data.

## Saída

### Planilha Excel (.xlsx)
Gerar planilha `IRPF2026_[Nome]_Calculo.xlsx` com abas:

1. **Resumo** — comparativo completa vs. simplificada com recomendação
2. **Cálculo Completo** — passo a passo detalhado com fórmulas
3. **Cálculo Simplificado** — passo a passo detalhado
4. **Consistência Patrimonial** — análise de variação
5. **Ganhos de Capital** — se aplicável
6. **Renda Variável** — se aplicável
7. **Carnê-Leão** — se aplicável
8. **Criptoativos** — apuração mensal de ganho de capital, teste da isenção dos R$ 35k (bruto, incluindo permutas), realização de prejuízo, rendimentos (staking/airdrop/mineração), DARFs 4600 e diagnóstico DeCripto (nacional x sem intermediário)
9. **Memória de Cálculo** — todas as premissas e fontes utilizadas

Ao gerar, leia primeiro a skill `xlsx`.

### Relatório
Gerar relatório em texto com:
- Resultado da declaração (a pagar ou a restituir)
- Modelo recomendado (completa ou simplificada) e economia
- Alertas de consistência patrimonial
- Apuração de cripto: ganho/prejuízo por mês, isenção aplicada, DARFs 4600
- Diagnóstico DeCripto (precisa entregar? quais carteiras/exchanges?)
- Pendências identificadas e observações técnicas

## Alertas Automáticos

Gerar alertas quando detectar:
- Imposto a pagar superior a R$ 100 (pode parcelar — informar regras)
- Restituição elevada (pode indicar retenção excessiva na fonte)
- Inconsistência patrimonial
- Deduções próximas dos limites legais
- DARFs de meses anteriores não pagos
- Diferenças entre carnê-leão pago e devido
- **Mês de cripto que ultrapassou R$ 35.000 sem registro como tributável no GCAP**
- **Mês acima de R$ 35.000 misturando venda com ganho e venda com prejuízo (ganho perde a isenção)**
- **Caso limítrofe**: soma de alienações do mês muito próxima de R$ 35.000 (revisar inclusão de permutas e critério bruto/líquido)
- Operações sem intermediário brasileiro > R$ 35k/mês sem alerta de DeCripto (entrega pelo contribuinte)
- Ganho de capital em cripto sem DARFs mensais (código 4600) correspondentes
- Staking, airdrop ou mineração recebidos sem inclusão como rendimento tributável
- Tratamento da isenção como "extinta" (LEMBRAR: MP 1.303/2025 caducou — isenção mantida)

## Próximo Passo

Após o cálculo, o fluxo segue para a skill `mapeamento-fichas` para traduzir os valores em campos do PGD/MIR.
