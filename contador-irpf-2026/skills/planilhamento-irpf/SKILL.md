---
name: planilhamento-irpf
description: "Skill de planilhamento automatizado e organização contábil para IRPF 2026 (ano-calendário 2025). Use esta skill quando o usuário mencionar: 'planilhar IRPF', 'montar planilha da declaração', 'organizar rendimentos', 'planilha de bens e direitos', 'planilha de dívidas', 'planilha de pagamentos', 'contabilidade de apoio', 'memória de cálculo', 'organizar dados para declaração', 'base de trabalho IRPF', 'consolidar dados IRPF', 'planilha de rendimentos', 'planilha de despesas médicas', ou qualquer variante de organização tabular dos dados fiscais para preenchimento da declaração. Acione também quando o contribuinte já tiver documentos coletados e precisar consolidá-los em formato estruturado para o PGD ou Meu Imposto de Renda."
---

# Planilhamento Automatizado — IRPF 2026

Esta skill consolida todos os dados fiscais coletados em planilhas estruturadas que servem como base de trabalho para o preenchimento da declaração IRPF 2026 (ano-calendário 2025). É a "contabilidade de apoio" da declaração.

## Pré-requisitos

Esta skill funciona melhor após a execução das skills `triagem-fiscal` e `coleta-documental`. Se o usuário não passou por essas etapas, solicite as informações mínimas necessárias.

Antes de gerar qualquer planilha, leia a skill `xlsx` para seguir as melhores práticas de formatação Excel.

## Estrutura da Planilha Mestre

Gerar uma planilha Excel (.xlsx) chamada `IRPF2026_[NomeContribuinte]_Planilhamento.xlsx` com as seguintes abas:

### Aba 1 — Rendimentos Tributáveis

| Coluna | Descrição |
|--------|-----------|
| Origem | PJ ou PF/Exterior |
| CNPJ/CPF Fonte | Documento da fonte pagadora |
| Nome Fonte | Nome da fonte pagadora |
| Rendimento Bruto | Valor total recebido |
| Contribuição Previd. | INSS descontado |
| IRRF | Imposto retido na fonte |
| 13º Salário | Valor do 13º |
| IRRF s/ 13º | IR retido sobre 13º |
| Pensão Alimentícia | Valor descontado, se houver |
| Ficha Destino | Código da ficha no PGD |

Incluir subtotais por fonte pagadora e total geral.

### Aba 2 — Rendimentos Isentos e Não Tributáveis

| Coluna | Descrição |
|--------|-----------|
| Código | Código da linha (01 a 26+) conforme tabela da Receita |
| Descrição | Tipo de rendimento isento |
| CNPJ/CPF Fonte | Fonte pagadora |
| Nome Fonte | Nome da fonte |
| Valor | Valor anual |
| Observação | Notas para o contador |

Exemplos de códigos comuns:
- 01: Bolsas de estudo e pesquisa
- 03: Capital de apólices de seguro
- 04: Indenizações por rescisão de contrato de trabalho (PDV etc.)
- 05: Lucros e dividendos recebidos
- 09: Parcela isenta de aposentadoria (65+)
- 12: Rendimentos de caderneta de poupança
- 26: Outros

### Aba 3 — Rendimentos Sujeitos à Tributação Exclusiva/Definitiva

| Coluna | Descrição |
|--------|-----------|
| Código | Código da linha conforme tabela |
| Descrição | Tipo de rendimento |
| CNPJ/CPF Fonte | Fonte pagadora |
| Nome Fonte | Nome da fonte |
| Valor | Valor anual |

Exemplos: 13º salário, ganhos de capital, rendimentos de aplicações financeiras, PLR, juros sobre capital próprio.

### Aba 4 — Pagamentos Efetuados (Deduções)

| Coluna | Descrição |
|--------|-----------|
| Código | Código de dedução (01-99) conforme tabela |
| Descrição | Tipo de pagamento |
| CPF/CNPJ Prestador | Documento do beneficiário |
| Nome Prestador | Nome do beneficiário |
| Valor Pago | Valor total pago no ano |
| Parcela Não Dedutível | Valor reembolsado ou não dedutível |
| Valor Dedutível | Valor efetivamente dedutível |
| Beneficiário | Titular / Dependente (qual) |
| Ficha Destino | Código no PGD |

Códigos de pagamento mais comuns:
- 01: Instrução no Brasil
- 02: Instrução no exterior
- 07: Pensão alimentícia judicial
- 08: Médicos no Brasil
- 09: Dentistas no Brasil
- 10: Psicólogos no Brasil
- 11: Fisioterapeutas
- 12: Fonoaudiólogos
- 13: Hospitais/clínicas no Brasil
- 21: Hospitalização e cirurgias
- 26: Planos de saúde
- 36: Previdência complementar (PGBL)
- 38: FAPI
- 40: Doações — Estatuto da Criança e do Adolescente
- 41: Doações — Estatuto do Idoso
- 43: Contribuição patronal de empregado doméstico
- 99: Outros

Incluir subtotais por tipo de dedução.

### Aba 5 — Bens e Direitos

| Coluna | Descrição |
|--------|-----------|
| Grupo | Grupo do bem (01 a 99) |
| Código | Código do bem dentro do grupo |
| Descrição do Grupo | Nome do grupo |
| País | Código do país (105 = Brasil) |
| Discriminação | Texto descritivo padronizado |
| Saldo 31/12/2024 | Valor declarado no ano anterior |
| Saldo 31/12/2025 | Valor atualizado |
| Variação | Diferença entre saldos |
| Origem dos Recursos | De onde veio o dinheiro para adquirir |
| Observação | Notas adicionais |

Grupos de bens mais comuns:
- 01: Bens imóveis
- 02: Bens móveis
- 03: Participações societárias
- 04: Aplicações e investimentos
- 05: Criptoativos (subgrupos: 01=Bitcoin, 02=Outras criptomoedas, 03=NFTs/Tokens Infungíveis, 04=Tokens referenciados em ativos, 99=Outros)
- 06: Depósito à vista e numerário
- 07: Fundos
- 09: Outros bens e direitos
- 99: Outros

Incluir total patrimonial em 31/12/2024 e 31/12/2025 e a variação.

### Aba 6 — Dívidas e Ônus Reais

| Coluna | Descrição |
|--------|-----------|
| Código | Código da dívida (11-19) |
| Descrição | Tipo de dívida |
| CNPJ/CPF Credor | Documento do credor |
| Nome Credor | Nome do credor |
| País | Código do país |
| Saldo 31/12/2024 | Saldo devedor no ano anterior |
| Valor Pago em 2025 | Total pago no ano |
| Saldo 31/12/2025 | Saldo devedor atual |
| Nº Parcelas Totais | Total de parcelas do contrato |
| Nº Parcelas Pagas | Parcelas já quitadas |
| Nº Parcelas Restantes | Parcelas a vencer |
| Discriminação | Detalhes do contrato |

Códigos de dívidas:
- 11: Estabelecimento bancário comercial
- 12: Sociedades de crédito, financiamento e investimento
- 13: Outras PJs
- 14: PFs
- 15: Empréstimos no exterior
- 16: Outras dívidas

**Cálculo da evolução da dívida:**
- Saldo 31/12/2025 = Saldo 31/12/2024 − Amortização em 2025 + Novos empréstimos em 2025
- Registrar memória de cálculo para cada dívida

### Aba 7 — Carnê-Leão / Autônomo

| Coluna | Descrição |
|--------|-----------|
| Mês | Janeiro a Dezembro 2025 |
| Receita Bruta | Total recebido de PF no mês |
| Deduções | Despesas dedutíveis (livro-caixa) |
| Base de Cálculo | Receita - Deduções |
| IRRF a Pagar | Cálculo pela tabela progressiva mensal |
| DARF Pago | Valor efetivamente recolhido |
| Diferença | DARF Pago - IRRF a Pagar |

### Aba 8 — Ganhos de Capital

| Coluna | Descrição |
|--------|-----------|
| Tipo de Bem | Imóvel, veículo, participação etc. |
| Data Aquisição | Quando foi comprado |
| Valor Aquisição | Custo de aquisição |
| Data Alienação | Quando foi vendido |
| Valor Alienação | Preço de venda |
| Ganho de Capital | Lucro na operação |
| Alíquota | 15% a 22,5% conforme faixa |
| Imposto Devido | Valor do IR sobre o ganho |
| DARF Pago | Valor recolhido |
| Isenção Aplicável | Se utilizou alguma isenção (ex: imóvel único até R$ 440.000) |

### Aba 9 — Renda Variável (se aplicável)

| Coluna | Descrição |
|--------|-----------|
| Mês | Janeiro a Dezembro 2025 |
| Operações Comuns — Resultado | Lucro ou prejuízo |
| Day-Trade — Resultado | Lucro ou prejuízo |
| Prejuízo Acumulado — Comum | Saldo de prejuízo a compensar |
| Prejuízo Acumulado — Day-Trade | Saldo de prejuízo a compensar |
| IR Devido — Comum (15%) | Sobre lucro líquido |
| IR Devido — Day-Trade (20%) | Sobre lucro líquido |
| IR Retido na Fonte | "Dedo-duro" retido pela corretora |
| DARF Pago | Valor recolhido |

### Aba 9B — Criptoativos (Controle DeCripto + IRPF)

Planilha auxiliar para controle completo de operações com criptoativos, mapeando tanto as obrigações do IRPF quanto os dados para a DeCripto (IN RFB nº 2.291/2025).

**Seção 1 — Registro por Operação (ano-calendário 2025)**

| Coluna | Descrição |
|--------|-----------|
| Data | DD/MM/AAAA |
| Tipo DeCripto | I=Compra e Venda / II=Permuta / III=Entrada / IV=Saída / V=Aquisição>U$50k / VI=Carteira não vinculada / VII=Perda Involuntária / VIII=Distrib. Primária / IX=Resgate |
| Subtipo (Entradas) | Airdrop / Staking / Mineração / Empréstimo / Venda de bens-serviços / Devolução garantias / Outras / Desconhecida |
| Subtipo (Saídas) | Para prestadora / Pagamento empréstimo / Garantias / Aquisição bens-serviços / Outras / Desconhecida |
| Criptoativo | Símbolo (BTC, ETH, USDT, etc.) |
| Quantidade | Número com até 10 decimais |
| Valor em Reais | Valor justo na data (sem taxas) |
| Taxas (R$) | Valor das taxas pagas |
| Método Avaliação | Cotação exchange / Ptax×USD / Site especializado / Estimativa |
| Exchange/Plataforma | Nome e CNPJ (BR) ou identificação (exterior) |
| Hash da Transação | Para operações em smart contract (opcional) |
| Custo Médio Unitário | Custo médio atualizado após a operação |
| Ganho/Perda Apurado | Valor líquido da operação (para ganho de capital) |
| DARF Pago (R$) | Imposto recolhido no mês (se > R$ 35k de ganho) |
| Obrigação DeCripto | SIM/NÃO (operação via exchange estrangeira/descentralizada/sem intermediário) |

**Seção 2 — Posição Patrimonial em Cripto (31/12/2024 e 31/12/2025)**

| Criptoativo | Quantidade 31/12/2024 | Custo Obtenção 31/12/2024 (R$) | Quantidade 31/12/2025 | Custo Obtenção 31/12/2025 (R$) | Grupo/Código Bens e Direitos |
|-------------|----------------------|-------------------------------|----------------------|-------------------------------|------------------------------|
| BTC | | | | | 05/01 |
| ETH | | | | | 05/02 |
| Outros | | | | | 05/99 |

**Seção 3 — Apuração Mensal de Ganho de Capital em Cripto**

| Mês | Receita Alienações | Custo de Aquisição | Ganho Bruto | Perdas Compensáveis | Ganho Líquido | Alíquota | Imposto Devido | DARF Pago | Diferença |
|-----|-------------------|-------------------|-------------|---------------------|---------------|----------|---------------|-----------|-----------|
| Jan | | | | | | 15-22,5% | | | |
| ... | | | | | | | | | |

**Tabela de Alíquotas — Ganho de Capital em Cripto:**
- Até R$ 5.000.000: 15%
- De R$ 5.000.000,01 a R$ 10.000.000: 17,5%
- De R$ 10.000.000,01 a R$ 30.000.000: 20%
- Acima de R$ 30.000.000: 22,5%

**Regras de Avaliação (Art. 10º e 11º da IN 2.291/2025):**
- Compra e Venda: valor efetivamente pago em reais
- Demais operações: valor de pares da exchange → valor contábil → site especializado → avaliação recente → estimativa razoável
- Conversão de moeda estrangeira: cotação de fechamento dólar (venda) Ptax/Bacen na data da operação

**Seção 4 — Rendimentos de Cripto Tributáveis**

| Tipo | Mês | Criptoativo | Quantidade | Valor de Mercado na Data (R$) | Natureza Tributária |
|------|-----|-------------|------------|------------------------------|---------------------|
| Staking | | | | | Rendimento tributável (carnê-leão se PF paga por PF) |
| Airdrop | | | | | Rendimento tributável na data do recebimento |
| Mineração | | | | | Rendimento tributável como atividade econômica |
| Pagamento recebido em cripto | | | | | Rendimento tributável |

**Nota DeCripto:** a obrigação de envio à Receita Federal via e-CAC começa em 01/07/2026. Para operações até 30/06/2026, aplicam-se as regras da IN 1.888/2019.

### Aba 10 — Variação Patrimonial

| Campo | Valor |
|-------|-------|
| Patrimônio em 31/12/2024 | [soma bens − dívidas] |
| Patrimônio em 31/12/2025 | [soma bens − dívidas] |
| Variação Patrimonial | [diferença] |
| Rendimentos Tributáveis | [total] |
| Rendimentos Isentos | [total] |
| Rendimentos Exclusivos | [total] |
| Despesas Estimadas de Vida | [estimativa] |
| Consistência | [variação ≤ rendimentos − despesas?] |
| Status | [OK / ATENÇÃO / CRÍTICO] |

Esta aba é fundamental para a verificação de consistência patrimonial (anti-malha).

### Aba 11 — Atividade Rural (se aplicável)

| Coluna | Descrição |
|--------|-----------|
| Tipo | Receita ou Despesa |
| Descrição | Detalhe da operação |
| Valor | Montante |
| Mês | Mês de referência |
| Documento | Nota fiscal ou recibo |

Com resumo: Receita Bruta, Despesas, Resultado (Lucro ou Prejuízo), Prejuízo acumulado de anos anteriores.

### Aba 12 — Dependentes e Alimentandos

| Coluna | Descrição |
|--------|-----------|
| Tipo | Dependente ou Alimentando |
| CPF | CPF obrigatório |
| Nome | Nome completo |
| Data Nascimento | DD/MM/AAAA |
| Relação | Cônjuge, filho, pai etc. |
| Possui Renda? | Sim/Não |
| Rendimentos | Se sim, quanto (será somado aos do titular) |

## Formatação e Regras da Planilha

- Usar formatação condicional para destacar pendências (amarelo) e inconsistências (vermelho)
- Todas as fórmulas devem ser verificáveis — sem valores hardcoded
- Cabeçalhos com filtro automático em todas as abas
- Proteção de células de fórmula (permitir edição apenas em células de input)
- Incluir rodapé com data de geração e versão

## Saída Adicional — Memória de Cálculo

Além da planilha, gerar um relatório resumo com:
- Totais por categoria de rendimento
- Total de deduções por tipo
- Comparativo simplificada vs. completa (prévia)
- Variação patrimonial e análise de consistência
- Lista de pendências e alertas

## Próximo Passo

Após o planilhamento completo, o fluxo segue para a skill `calculo-tributario` para apuração do imposto.
