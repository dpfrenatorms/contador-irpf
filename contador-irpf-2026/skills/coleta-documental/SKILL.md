---
name: coleta-documental
description: "Skill de coleta, classificação e organização documental para IRPF 2026 (ano-calendário 2025). Use esta skill quando o usuário mencionar: 'organizar documentos IRPF', 'classificar documentos', 'coleta documental', 'informes de rendimentos', 'recibos médicos', 'comprovantes', 'extrair dados de PDF', 'ler informe de rendimento', 'processar documentos fiscais', 'OCR de documentos', 'extrair CNPJ', 'extrair valores', 'leitura fiscal', ou qualquer variante de recebimento e organização de documentos para declaração de IRPF. Acione também quando o usuário fizer upload de PDFs, imagens ou planilhas contendo informes de rendimentos, recibos, contratos, extratos bancários ou qualquer documento fiscal. Esta skill combina as capacidades de coleta (Skill 2) e leitura fiscal (Skill 4) do fluxo IRPF."
---

# Coleta e Classificação Documental — IRPF 2026

Esta skill recebe, classifica, extrai dados e organiza documentos fiscais do contribuinte para a Declaração IRPF 2026 (ano-calendário 2025). Ela transforma documentos soltos em uma base estruturada de trabalho.

## Tipos de Documentos Esperados

### Categoria 1 — Informes de Rendimentos
- Informe de rendimentos de PJ (empregador, banco, corretora, previdência)
- Informe de rendimentos de investimentos (renda fixa, FIIs, ações, CDBs, LCIs/LCAs)
- Informe de rendimentos do INSS
- Informe de aluguéis recebidos (imobiliária ou direto)
- DIRF consolidada

### Categoria 2 — Despesas Dedutíveis
- Recibos médicos (consultas, exames, internações, planos de saúde)
- Recibos odontológicos
- Recibos de psicólogos, fisioterapeutas e fonoaudiólogos
- Comprovantes de despesas com educação (escola, faculdade, pós-graduação)
- Comprovantes de pensão alimentícia judicial

### Categoria 3 — Bens e Direitos
- Escrituras de imóveis
- Contratos de compra e venda
- CRVs de veículos (Renavam)
- Extratos de investimentos com saldo em 31/12/2024 e 31/12/2025
- Extratos bancários com saldo em 31/12/2024 e 31/12/2025
- Posição consolidada de investimentos (B3, corretoras)
- Documentos de participações societárias
- Notas de criptoativos

### Categoria 3B — Criptoativos (DeCripto + IRPF)

Documentação específica para operações com criptoativos, necessária tanto para o IRPF 2026 (Bens e Direitos, Ganhos de Capital) quanto para a DeCripto (IN RFB nº 2.291/2025, obrigatória a partir de 01/07/2026):

**Por tipo de operação (conforme Art. 6º da IN 2.291/2025):**
- **Compra e Venda:** histórico de transações da exchange com data, símbolo, quantidade, valor em reais, taxas
- **Permuta:** registros de troca entre criptoativos com valor de mercado na data (Ptax/USD→BRL)
- **Staking (Tipo III - Renda staking):** extrato de recompensas com data e valor de cada crédito
- **Airdrop (Tipo III - Airdrop):** histórico de recebimentos gratuitos com data, quantidade e valor de mercado na data
- **Mineração (Tipo III - Renda mineração):** registros de recompensas com data, quantidade e valor
- **Empréstimo tomado (Tipo III - Empréstimo):** contrato e extratos de criptoativo recebido como empréstimo
- **Transferência para carteira não vinculada (Tipo VI):** registros de endereços de carteira, datas e valores
- **Perda Involuntária (Tipo VII):** B.O. (furto/hack), prints de erro, declaração do ocorrido com data e valor
- **Aquisição de bens/serviços > U$ 50.000 (Tipo V):** nota fiscal ou contrato + prova de pagamento em cripto

**Por origem da custódia:**
- Exchange nacional: Informe de Rendimentos + histórico completo de operações exportado em CSV/PDF
- Exchange estrangeira: Equivalente ao informe de rendimentos + histórico completo (observar que a partir de 01/07/2026 a DeCripto substitui o reporte manual para PF/PJ)
- Carteira própria (self-custody): Histórico de transações blockchain (hash de cada tx), extratos de wallets hardware/software

**Campos obrigatórios a extrair de cada operação cripto:**
| Campo | Descrição |
|-------|-----------|
| Data | DD/MM/AAAA da operação |
| Tipo de Operação | Conforme códigos I a IX do Art. 6º |
| Criptoativo | Símbolo (BTC, ETH, USDT etc.) |
| Quantidade | Até 10 casas decimais |
| Valor em Reais | Valor justo na data (excluindo taxas) |
| Taxas | Valor das taxas em reais |
| Método de Avaliação | Cotação da exchange / Ptax × USD / site especializado / estimativa |
| Custo de Obtenção | Para saldo em 31/12/2025 |
| Exchange / Plataforma | Nome e CNPJ (se BR) ou identificação (se exterior) |

**Atenção à transição de vigência:**
- Operações até 30/06/2026: sujeitas à IN 1.888/2019 (reporte mensal pela exchange nacional se > R$ 30k, ou pelo contribuinte se > R$ 30k sem intermediário nacional)
- Operações a partir de 01/07/2026: sujeitas à DeCripto (IN 2.291/2025)

### Categoria 4 — Dívidas e Ônus Reais
- Contratos de financiamento imobiliário (parcelas pagas, saldo devedor)
- Contratos de financiamento de veículos
- Contratos de empréstimos pessoais/consignados
- Demonstrativos de evolução da dívida

### Categoria 5 — Documentos Complementares
- DARFs pagos (carnê-leão, ganho de capital, renda variável)
- Livro-caixa (se autônomo)
- Comprovantes de doações incentivadas
- Documentos de dependentes e alimentandos (CPF, certidão)
- Comprovantes de contribuição previdenciária (PGBL, previdência privada)

## Fluxo de Processamento

### Passo 1 — Recebimento

Quando o usuário fizer upload de documentos:

1. Identificar o formato do arquivo (PDF, imagem, planilha, texto)
2. Para PDFs: usar a skill `pdf` para extrair texto e tabelas
3. Para imagens: usar capacidade visual nativa para ler o conteúdo
4. Para planilhas: usar a skill `xlsx` para ler os dados
5. Registrar o nome do arquivo original e data de recebimento

### Passo 2 — Classificação Automática

Para cada documento recebido, classificar em:

| Campo | O que extrair |
|-------|--------------|
| **Tipo** | Informe de rendimento / Recibo médico / Extrato / Contrato / DARF / Outro |
| **Categoria** | 1-Rendimentos / 2-Despesas / 3-Bens / 4-Dívidas / 5-Complementar |
| **Fonte** | Nome e CNPJ/CPF da fonte pagadora ou prestador |
| **Período** | Ano-calendário ou período de referência |
| **Contribuinte ou Dependente** | A quem se refere o documento |

### Passo 3 — Extração de Dados Fiscais

Extrair de cada documento os seguintes campos quando aplicáveis:

**De Informes de Rendimentos:**
- CNPJ e nome da fonte pagadora
- Rendimentos tributáveis (total anual)
- Contribuição previdenciária oficial (INSS)
- Imposto de renda retido na fonte (IRRF)
- 13º salário (valor e IR retido)
- Rendimentos isentos e não tributáveis (por linha)
- Rendimentos sujeitos à tributação exclusiva/definitiva
- Pensão alimentícia (se descontada em folha)

**De Recibos Médicos/Educação:**
- CPF/CNPJ do prestador
- Nome do prestador
- Valor pago
- Data do pagamento
- Natureza (consulta, exame, mensalidade etc.)
- Beneficiário (titular ou dependente — identificar qual)

**De Extratos e Posições de Investimento:**
- Instituição financeira (CNPJ e nome)
- Tipo de investimento/conta
- Saldo em 31/12/2024
- Saldo em 31/12/2025
- Rendimentos no período
- IR retido na fonte

**De Contratos e Escrituras:**
- Tipo de bem (imóvel, veículo, etc.)
- Data de aquisição
- Valor de aquisição
- Forma de pagamento (à vista, financiado)
- Dados do financiamento (banco, prazo, parcelas)
- Localização/identificação do bem
- Matrícula/registro

**De Dívidas e Financiamentos:**
- Credor (CNPJ/nome)
- Natureza da dívida (código)
- Saldo em 31/12/2024
- Valor pago em 2025
- Saldo em 31/12/2025
- Parcelas restantes

**De DARFs:**
- Código de receita
- Período de apuração
- Valor principal
- Data de pagamento
- Se há multa/juros

### Passo 4 — Normalização

Padronizar todos os dados extraídos:
- CPF: formato XXX.XXX.XXX-XX
- CNPJ: formato XX.XXX.XXX/XXXX-XX
- Valores: formato numérico com 2 casas decimais, sem R$
- Datas: formato DD/MM/AAAA
- Remover espaços extras e caracteres especiais
- Validar dígitos verificadores de CPF e CNPJ

### Passo 5 — Checagem de Completude

Comparar os documentos recebidos com o checklist gerado na triagem fiscal:

```
CHECKLIST DE DOCUMENTOS
========================
[✓] Informe de rendimentos — Empresa X (CNPJ: XX.XXX.XXX/XXXX-XX)
[✓] Extrato bancário — Banco Y — Saldo 31/12/2024 e 31/12/2025
[ ] Informe de investimentos — Corretora Z — PENDENTE
[ ] Recibos médicos — Dr. Fulano — PENDENTE
[✓] Contrato de financiamento — Imóvel Rua ABC
```

Alertar sobre documentos faltantes e solicitar ao usuário.

**Checklist específico para contribuintes com criptoativos:**
```
CRIPTOATIVOS — DOCUMENTAÇÃO DECRIPTO / IRPF
=============================================
[ ] Histórico completo de operações 2025 — Exchange Nacional
[ ] Histórico completo de operações 2025 — Exchange Estrangeira (se aplicável)
[ ] Extratos de staking/recompensas 2025 (se aplicável)
[ ] Histórico de airdrops recebidos 2025 (se aplicável)
[ ] Registros de mineração 2025 (se aplicável)
[ ] Posição (saldo + custo de obtenção) em 31/12/2024
[ ] Posição (saldo + custo de obtenção) em 31/12/2025
[ ] DARFs de ganho de capital pagos mensalmente em 2025 (se ganho > R$ 35k/mês)
[ ] Documentação de perdas involuntárias (B.O., prints, declaração)
[ ] Contratos de empréstimos em cripto (se aplicável)
```

### Passo 6 — Reconciliação Preliminar

Realizar verificações cruzadas básicas:
- Valores do informe de rendimentos vs. holerites (se disponíveis)
- Saldos bancários vs. informes das instituições
- Totais de despesas médicas vs. recibos individuais
- Valores de dívidas vs. contratos vs. parcelas pagas

Registrar divergências encontradas para revisão pelo contador.

## Saída

Gerar uma **planilha Excel (.xlsx)** com as seguintes abas:

1. **Resumo** — visão geral de todos os documentos recebidos, status e pendências
2. **Rendimentos** — todos os rendimentos extraídos, classificados por tipo
3. **Despesas** — todas as despesas dedutíveis, com CPF/CNPJ do prestador
4. **Bens e Saldos** — posição patrimonial com saldos em 31/12/2024 e 31/12/2025
5. **Dívidas** — todas as dívidas com saldos e evolução
6. **DARFs** — todos os DARFs pagos organizados por código
7. **Pendências** — documentos faltantes e divergências encontradas
8. **Log** — registro de todos os documentos processados com data e observações

Ao gerar a planilha, leia primeiro a skill `xlsx` para seguir as melhores práticas de formatação.

Adicionalmente, gerar um **relatório resumo** em texto com:
- Total de documentos processados
- Documentos pendentes
- Divergências encontradas
- Próximos passos recomendados

## Boas Práticas

- Nunca descartar informação — se um campo não é claro, registrar com flag "VERIFICAR"
- Manter rastreabilidade: cada dado extraído deve indicar de qual documento veio
- Em caso de dúvida na classificação, perguntar ao usuário
- Documentos ilegíveis devem ser sinalizados para digitalização melhor
- Após a coleta completa, o próximo passo é a skill `planilhamento-irpf`

## Scripts Auxiliares

O diretório `scripts/` contém utilitários para validação:
- Leia `scripts/validar_cpf_cnpj.py` para validação de dígitos verificadores
- Use web search para confirmar CNPJs no site da Receita Federal quando necessário
