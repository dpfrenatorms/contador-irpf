# Contador IRPF 2026

Plugin para Claude Cowork que transforma o assistente em um **copiloto tributário especialista em Declaração de Imposto de Renda Pessoa Física 2026** (ano-calendário 2025), regulamentada pela IN RFB nº 2.312/2026.

## O que este plugin faz

Automatiza o trabalho operacional do contador na elaboração de declarações IRPF, mantendo o controle técnico e jurídico nas mãos do profissional. O agente funciona como um assistente inteligente que:

- Avalia o perfil fiscal do contribuinte e identifica riscos
- Recebe, classifica e extrai dados de documentos fiscais
- Organiza tudo em planilhas estruturadas por ficha do IRPF
- Calcula o imposto e compara modelos (completa vs. simplificada)
- Gera roteiros de preenchimento prontos para digitação no PGD/MIR
- Executa validação anti-malha antes do envio

## Skills Incluídas

| Skill | Descrição | Quando usar |
|-------|-----------|-------------|
| **triagem-fiscal** | Avaliação preliminar do contribuinte: obrigatoriedade, perfil, complexidade, riscos | Novo cliente, início de declaração |
| **coleta-documental** | Recebimento, classificação e extração de dados de PDFs, informes, recibos | Upload de documentos fiscais |
| **planilhamento-irpf** | Consolidação em planilha mestre com 12 abas (rendimentos, bens, dívidas etc.) | Organizar dados para a declaração |
| **calculo-tributario** | Apuração do imposto, comparativo completa/simplificada, consistência patrimonial | Calcular resultado da declaração |
| **mapeamento-fichas** | Tradução para fichas do PGD/MIR, textos de discriminação, validação anti-malha | Preparar preenchimento final |

## Fluxo de Trabalho Recomendado

```
1. Triagem Fiscal
   └── Mapa do contribuinte, checklist de documentos

2. Coleta Documental
   └── Upload e classificação de todos os documentos

3. Planilhamento
   └── Consolidação em planilha mestre estruturada

4. Cálculo Tributário
   └── Apuração, comparativo, consistência patrimonial

5. Mapeamento de Fichas
   └── Roteiro de preenchimento + validação anti-malha

6. Preenchimento no PGD/MIR (pelo contador)
   └── Digitação assistida com base no roteiro gerado
```

## Scripts Auxiliares

- `coleta-documental/scripts/validar_cpf_cnpj.py` — Validação de dígitos verificadores de CPF e CNPJ
- `calculo-tributario/scripts/calcular_irpf.py` — Cálculo do imposto pela tabela progressiva com comparativo

## Referências Incluídas

- `mapeamento-fichas/references/fichas_irpf.md` — Códigos completos de bens, dívidas, rendimentos, pagamentos e dependentes
- `triagem-fiscal/references/legislacao_irpf.md` — Referência de legislação e fontes de consulta online
- `calculo-tributario/references/legislacao_irpf.md` — Mesma referência legislativa para o módulo de cálculo

## Limites e Responsabilidades

Este plugin é um **copiloto tributário**, não um robô autônomo. Ele:

- **NÃO** faz login automático em conta gov.br
- **NÃO** transmite a declaração
- **NÃO** aceita termos em nome do contribuinte
- **NÃO** substitui a responsabilidade técnica do contador

O contador permanece como responsável técnico final por toda declaração.

## Requisitos

- Claude Cowork com acesso a ferramentas de arquivo (Read, Write, Edit)
- Acesso a web search para consulta de legislação atualizada
- Skill `xlsx` do Cowork para geração de planilhas formatadas
- Python 3.x disponível para execução dos scripts auxiliares
