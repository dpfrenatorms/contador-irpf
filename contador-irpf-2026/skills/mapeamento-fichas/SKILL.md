---
name: mapeamento-fichas
description: "Skill de mapeamento e preenchimento assistido das fichas do IRPF 2026 (PGD/Meu Imposto de Renda). Use esta skill quando o usuário mencionar: 'preencher fichas', 'mapear fichas', 'fichas do IRPF', 'ficha de rendimentos', 'ficha de bens', 'ficha de dívidas', 'ficha de pagamentos', 'ficha de dependentes', 'preenchimento PGD', 'Meu Imposto de Renda', 'discriminação de bens', 'texto para ficha', 'roteiro de preenchimento', 'minuta de declaração', 'como preencher a ficha', 'qual código usar', 'código de bem', 'código de dívida', 'código de rendimento', 'validação da declaração', 'pré-malha', 'anti-malha', ou qualquer variante de tradução dos dados fiscais para o formato das fichas do programa IRPF. Esta skill combina as funções de mapeamento (Skill 8), preenchimento assistido (Skill 9) e validação anti-malha (Skill 10) do fluxo IRPF."
---

# Mapeamento para Fichas do IRPF e Preenchimento Assistido — IRPF 2026

Esta skill traduz os dados fiscais planilhados e calculados para o formato exato das fichas do PGD (Programa Gerador da Declaração) ou do sistema Meu Imposto de Renda, gerando roteiros de preenchimento, textos padronizados de discriminação e alertas de validação anti-malha.

## Pré-requisitos

Esta skill funciona após as skills `planilhamento-irpf` e `calculo-tributario`. Se os dados ainda não foram consolidados, solicitar as informações mínimas.

Para confirmar códigos e regras atualizadas, usar web search no site da Receita Federal: https://www.gov.br/receitafederal

## Fichas da Declaração IRPF 2026

Leia o arquivo `references/fichas_irpf.md` para a referência completa de códigos. Abaixo está o resumo das fichas principais:

### Ficha: Identificação do Contribuinte
- Nome, CPF, data de nascimento, título de eleitor
- Endereço, natureza da ocupação, código da ocupação principal
- Tipo de declaração (ajuste anual, espólio, saída definitiva)

### Ficha: Dependentes
- Tipo de dependente (código 11 a 99)
- CPF obrigatório para todos os dependentes
- Nome, data de nascimento
- Se saiu da relação de dependência em 2025

Códigos de dependentes comuns:
- 11: Companheiro(a) com quem tenha filho ou viva há mais de 5 anos
- 21: Filho(a) ou enteado(a) até 21 anos
- 22: Filho(a) ou enteado(a) universitário ou cursando escola técnica de 2º grau até 24 anos
- 24: Irmão(ã), neto(a) ou bisneto(a) sem arrimo dos pais, até 21 anos (ou 24 se universitário)
- 31: Pais, avós e bisavós
- 41: Menor pobre que o contribuinte crie e eduque (até 21 anos)
- 51: Pessoa absolutamente incapaz

### Ficha: Alimentandos
- CPF do alimentando
- Nome
- Data de nascimento
- Se residente no Brasil ou no exterior

### Ficha: Rendimentos Tributáveis Recebidos de PJ
Para cada fonte pagadora:
- CNPJ e nome da fonte pagadora
- Rendimentos recebidos
- Contribuição previdenciária oficial
- Imposto retido na fonte
- 13º salário
- IRRF sobre 13º

### Ficha: Rendimentos de Criptoativos (Staking, Airdrop, Mineração)

Rendimentos recebidos em criptoativos devem ser tributados pelo **valor de mercado na data do recebimento**:

| Tipo | Ficha no PGD | Código | Observação |
|------|-------------|--------|------------|
| Staking (pago por exchange nacional/PJ) | Rendimentos Tributáveis de PJ | — | CNPJ da exchange, valor em reais na data |
| Staking (pago por protocolo/PF) | Rendimentos Tributáveis de PF/Exterior — Carnê-Leão | — | Declarar mês a mês; recolher carnê-leão |
| Airdrop | Rendimentos Tributáveis (PF ou PJ) | — | Valor de mercado na data do recebimento; confirmar posição da RFB via web search |
| Mineração | Rendimentos Tributáveis de PF | — | Pode ser tratado como atividade autônoma; livro-caixa aplicável |
| Juros de empréstimo em cripto recebido | Rendimentos Tributáveis | — | Conforme natureza do pagador |

### Ficha: Rendimentos Tributáveis Recebidos de PF/Exterior
- CPF do pagador (se PF) ou identificação da fonte (se exterior)
- Rendimentos mês a mês (janeiro a dezembro)
- Carnê-leão pago mês a mês
- Deduções livro-caixa (se autônomo)
- País (se rendimento do exterior)

### Ficha: Rendimentos Isentos e Não Tributáveis
Cada item com código específico. Referência em `references/fichas_irpf.md`.

### Ficha: Rendimentos Sujeitos à Tributação Exclusiva/Definitiva
Cada item com código específico. Referência em `references/fichas_irpf.md`.

### Ficha: Pagamentos Efetuados
Para cada pagamento:
- Código do pagamento (01-99)
- CPF/CNPJ do prestador
- Nome do prestador
- Valor pago
- Parcela não dedutível / valor reembolsado
- Se é do titular ou de dependente/alimentando

### Ficha: Bens e Direitos
Para cada bem:
- Grupo e código do bem
- Localização (país)
- Discriminação (texto padronizado)
- Situação em 31/12/2024 (valor)
- Situação em 31/12/2025 (valor)
- Dados complementares dependendo do tipo (IPTU, Renavam, CNPJ etc.)

### Ficha: Dívidas e Ônus Reais
Para cada dívida:
- Código da dívida (11-16)
- Discriminação (texto padronizado)
- Situação em 31/12/2024
- Situação em 31/12/2025

### Ficha: Doações Efetuadas
- Código da doação
- CNPJ do fundo/entidade
- Nome
- Valor

### Ficha: Renda Variável (se aplicável)
- Resultados mês a mês por tipo de operação
- Prejuízos a compensar
- IR retido na fonte (dedo-duro)
- IR pago via DARF

### Ficha: Ganhos de Capital
- Importar dados do GCAP (programa auxiliar)
- Tipo de bem, datas, valores de aquisição e alienação

**Criptoativos no GCAP (revisão jun/2026):**
- **Isenção mensal de R$ 35.000 MANTIDA** (a MP 1.303/2025, que a extinguiria e unificaria a alíquota em 17,5%, caducou). Reconfirmar via web search. Alíquotas progressivas 15%–22,5%; DARF **4600**, mensal.
- O **teste dos R$ 35k** usa o **valor de alienação bruto** e **inclui as permutas cripto-a-cripto** do mês (apenas a perna do ativo entregue; sem dupla contagem). Ultrapassar o teto por pouco torna **todo o mês tributável**.
- **Mês que ultrapassar R$ 35.000 deve ser registrado no GCAP como tributável**, ainda que o resultado seja prejuízo (DARF zerado). **Prejuízo de cripto NÃO é compensável** com ganhos de outros meses/ativos.
- Importar o arquivo do GCAP na ficha apenas quando houver mês com venda **acima de R$ 35k e com lucro** (DARF pago); meses isentos não geram importação, mas mantêm a memória de custo médio.

### Ficha: Atividade Rural
- Receitas e despesas da atividade rural
- Resultado (lucro ou prejuízo)
- Prejuízos de anos anteriores

## Textos Padronizados de Discriminação

Para cada tipo de bem/dívida, gerar textos padronizados seguindo o padrão da Receita:

### Imóveis
```
Apartamento [nº] [quartos]q, [bairro], [cidade]-[UF]. Matrícula nº [xxx] do [nº] Cartório de Registro de Imóveis de [cidade]-[UF]. Adquirido em [data] de [vendedor] (CPF/CNPJ [xxx]). Inscrição IPTU nº [xxx]. [Financiado pela [banco] — contrato nº [xxx] / Adquirido à vista].
```

### Veículos
```
[Marca] [Modelo] [ano/modelo], placa [XXX-0000], Renavam [xxx]. Adquirido em [data] de [vendedor] (CPF/CNPJ [xxx]) por R$ [valor]. [Financiado pela [banco] — contrato nº [xxx] / Adquirido à vista].
```

### Contas Bancárias
```
Conta corrente nº [xxx], agência [xxx], [Nome do Banco] (CNPJ [xxx]).
```

### Investimentos — Renda Fixa
```
Aplicações em [tipo: CDB/LCI/LCA/Tesouro Direto] junto a [instituição] (CNPJ [xxx]).
```

### Investimentos — Ações
```
Ações diversas custodiadas na [corretora] (CNPJ [xxx]). Posição detalhada em controle auxiliar.
```

### Investimentos — Fundos
```
Cotas do fundo [nome do fundo] — CNPJ [xxx], administrado por [administrador].
```

### Criptoativos
```
Criptoativos — [símbolo: BTC/ETH/USDT/outros] — [nome do ativo]. Custodiados na [exchange] (CNPJ [xxx], se BR) / em carteira própria (hardware wallet / software wallet). Quantidade em 31/12/2025: [xxx] unidades. Custo de aquisição total em 31/12/2025: R$ [valor]. Operações em 2025: [descrição resumida: compras, vendas, staking etc.]. [Se exchange estrangeira: identificação da prestadora: [nome], [país], [URL/identificação]].
```

**Grupos e códigos de criptoativos no PGD (Bens e Direitos — Grupo 05):**
| Código | Tipo |
|--------|------|
| 01 | Bitcoin (BTC) |
| 02 | Outras criptomoedas (ETH, SOL, BNB etc.) |
| 03 | NFTs e Tokens Infungíveis |
| 04 | Tokens referenciados em ativos (stablecoins, tokens de RWA) |
| 99 | Outros criptoativos não classificados acima |

**Valor a declarar:** custo de aquisição (não valor de mercado). Se valor de mercado em 31/12/2025 for inferior ao custo, não há ajuste na ficha Bens — a perda só é realizada na alienação.

**Nota DeCripto (revisão jun/2026):** a declaração de criptoativos no IRPF (ficha Bens e Direitos) é distinta e independente da DeCripto (IN 2.291/2025). A DeCripto reporta operações mensalmente; o IRPF reporta o patrimônio anualmente. Quem entrega a DeCripto: **operações via exchange/intermediário nacional são reportadas pela própria exchange** (contribuinte não entrega); **operações sem intermediário brasileiro** (exchange estrangeira, DeFi, P2P, auto-custódia) **> R$ 35k/mês** são entregues pelo **contribuinte**, mensal, via **e-CAC** (formulário online: conta **gov.br nível ouro**; envio em arquivo: **certificado ICP-Brasil**), a partir de **01/07/2026** (1º envio até 31/07/2026). Há também **entrega ANUAL** (informações agregadas), até o **último dia útil de janeiro** do ano seguinte (modelo final em desenvolvimento — confirmar).

### Participações Societárias
```
[Quantidade ou %] quotas/ações de [Nome da Empresa] — CNPJ [xxx]. Capital social integralizado: R$ [valor].
```

### Previdência Privada
```
Plano de previdência complementar [PGBL/VGBL] — [nome do plano] junto a [instituição] (CNPJ [xxx]).
```

### Dívidas — Financiamento Imobiliário
```
Financiamento imobiliário junto a [banco] (CNPJ [xxx]), contrato nº [xxx], para aquisição de [descrição do imóvel]. Prazo: [xxx] meses. Prestação mensal: R$ [valor].
```

### Dívidas — Financiamento de Veículo
```
Financiamento de veículo junto a [banco/financeira] (CNPJ [xxx]), contrato nº [xxx]. Veículo: [descrição]. Prazo: [xxx] meses.
```

### Dívidas — Empréstimo
```
Empréstimo [pessoal/consignado] junto a [banco] (CNPJ [xxx]), contrato nº [xxx]. Prazo: [xxx] meses.
```

## Regras de Preenchimento Importantes

### Bens Financiados
Para imóveis financiados: o valor declarado na ficha Bens e Direitos é o valor efetivamente pago (entrada + parcelas pagas até a data), NÃO o valor total do imóvel. A dívida do financiamento NÃO entra na ficha Dívidas e Ônus Reais — ela está embutida na evolução do valor do bem.

**Exceção:** financiamento com garantia de bem já quitado (alienação fiduciária sobre imóvel livre) — nesse caso, o bem entra pelo valor total na ficha Bens e a dívida entra na ficha Dívidas.

### Saldos de Bens
- Saldo em 31/12/2024: deve ser igual ao declarado no IRPF 2025 (ano anterior)
- Saldo em 31/12/2025: saldo anterior + aquisições/pagamentos em 2025
- Para investimentos: usar o saldo informado pela instituição financeira (custo de aquisição, não valor de mercado — exceto para FIIs na declaração de ajuste anual)

### Rendimentos de Dependentes
Todos os rendimentos de dependentes devem ser incluídos na declaração do titular. Isso inclui salários, aposentadorias, rendimentos de investimentos, etc.

### PGBL vs. VGBL
- PGBL: contribuições vão na ficha Pagamentos Efetuados (código 36), saldo vai na ficha Bens (grupo 07, código 01)
- VGBL: NÃO dedutível; saldo vai na ficha Bens (grupo 07, código 01), rendimentos são tributados na fonte

## Validação Anti-Malha

Antes de finalizar, executar as seguintes verificações:

### Checklist de Validação

1. **Rendimentos vs. DIRF**: todos os informes de rendimento foram lançados?
2. **Despesas médicas**: todas possuem CPF/CNPJ válido e recibo?
3. **Variação patrimonial**: compatível com rendimentos declarados?
4. **Bens sem origem**: todo bem novo tem origem de recursos explicável?
5. **Dívidas**: saldo devedor coerente com pagamentos?
6. **Dependentes**: CPF válido, sem duplicidade com outra declaração?
7. **Contas bancárias**: todas as contas com saldo > R$ 140 foram declaradas?
8. **Investimentos**: todas as posições informadas pelas instituições financeiras estão na declaração?
9. **DARFs**: todos os DARFs pagos foram informados?
10. **Doações**: valores dentro dos limites legais?
11. **Instrução**: valor dentro do teto por beneficiário?
12. **PGBL**: dentro do limite de 12%?
13. **Criptoativos**: valor declarado é o custo de aquisição (não valor de mercado)?
14. **Ganho de capital cripto**: DARFs mensais (código 4600) conferem com as apurações?
15. **Staking/Airdrop/Mineração**: rendimentos declarados como tributáveis?
16. **DeCripto**: contribuinte foi alertado sobre a obrigação acessória (IN 2.291/2025)? Lembrar: exchange nacional reporta sozinha; o contribuinte só entrega para operações SEM intermediário brasileiro > R$ 35k/mês (e-CAC; gov.br ouro p/ formulário, certificado p/ arquivo; início 01/07/2026).
17. **Isenção de cripto**: não tratar como extinta — a MP 1.303/2025 caducou e a isenção mensal de R$ 35k segue vigente (reconfirmar via web search).
18. **Mês de cripto > R$ 35k**: registrado no GCAP como tributável mesmo se prejuízo? (Prejuízo de cripto não é compensável.)

### Alertas por Nível

**🔴 CRÍTICO — Risco alto de malha:**
- Rendimento informado em DIRF não declarado
- Ganho de capital em criptoativos sem DARFs mensais correspondentes (código 4600)
- Staking/airdrop/mineração com valor relevante não declarado como rendimento tributável
- Variação patrimonial incompatível
- Despesa médica sem CPF/CNPJ
- Bem adquirido sem origem financeira compatível

**🟡 ATENÇÃO — Risco médio:**
- Despesas médicas elevadas (> 30% da renda)
- Contribuinte com operações em exchange estrangeira ou plataforma descentralizada > R$ 35k/mês sem alerta sobre DeCripto
- Permuta de criptoativos não reconhecida como fato gerador de ganho de capital
- Criptoativos declarados pelo valor de mercado em vez do custo de aquisição
- Deduções próximas do limite legal
- Dependente com renda própria significativa
- Conta ou investimento não declarado

**🟢 INFORMATIVO:**
- Possibilidade de otimização fiscal
- Doação com incentivo fiscal não utilizado
- Previdência privada com dedução não utilizada

## Saída

### Roteiro de Preenchimento (.xlsx)
Planilha `IRPF2026_[Nome]_Roteiro_Preenchimento.xlsx` com abas:

1. **Roteiro** — ficha por ficha, campo por campo, com os valores a digitar
2. **Discriminações** — textos prontos para copiar/colar nos campos de discriminação
3. **Validação** — checklist anti-malha com status de cada verificação
4. **Alertas** — todos os alertas classificados por nível
5. **Observações** — notas técnicas e premissas adotadas

Ao gerar, leia primeiro a skill `xlsx`.

### Relatório de Validação
Relatório resumo com:
- Status geral da declaração (pronta / pendências)
- Lista de pendências por prioridade
- Recomendações finais antes do envio
- Lembrete: o contador deve revisar e validar antes da transmissão

## Observações Finais

- Esta skill NÃO realiza login no gov.br nem transmite a declaração
- O preenchimento é preparatório — o ato de digitar/importar no PGD é do contador
- Toda decisão técnica deve ser documentada na memória de cálculo
- Em caso de dúvida sobre códigos ou regras, consultar via web search no site da Receita
- Sugerir ao contribuinte/contador que utilize a declaração pré-preenchida como base e conferência adicional
