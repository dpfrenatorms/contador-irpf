# Contador IRPF 2026 — Marketplace

Marketplace pessoal do plugin **contador-irpf-2026** para Claude Code — agente contador especialista
em Declaração de IRPF 2026 (ano-calendário 2025), com suporte a criptoativos e à DeCripto.

## Conteúdo

Um plugin: **`contador-irpf-2026`** (v0.3.0), com 5 skills:

| Skill | Função |
|---|---|
| `triagem-fiscal` | Avaliação preliminar do contribuinte (sempre a 1ª) |
| `coleta-documental` | Coleta e organização documental |
| `planilhamento-irpf` | Planilhas estruturadas de apoio |
| `calculo-tributario` | Apuração do imposto, ganho de capital, cripto |
| `mapeamento-fichas` | Tradução para as fichas do PGD/MIR + anti-malha |

## Atualizações normativas (v2.1 — jun/2026)

- **Isenção mensal de R$ 35.000** na alienação de cripto **mantida** (a MP 1.303/2025 caducou — não tratar como extinta).
- **Regime NACIONAL × EXTERIOR**: cripto via exchange estrangeira tende ao regime do exterior (Lei 14.754/2023 — 15% fixo, apuração anual na DAA, sem isenção de R$ 35k, sem DARF mensal). *Interpretação predominante, confirmar caso a caso.*
- **DeCripto (IN RFB nº 2.291/2025)**: componentes **mensal** e **anual** (entrega anual até o último dia útil de janeiro); início 01/07/2026.

> As skills sinalizam pontos em disputa/em desenvolvimento e instruem reconfirmar via fontes oficiais (gov.br/Receita Federal, in.gov.br/DOU, planalto).

## Instalação no Claude Code

A partir do GitHub:

```
/plugin marketplace add <usuario>/contador-irpf-2026-marketplace
/plugin install contador-irpf-2026@contador-irpf-2026-marketplace
```

Ou a partir de uma cópia local:

```
/plugin marketplace add C:\Users\dpfre\plugins\contador-irpf-2026-marketplace
/plugin install contador-irpf-2026@contador-irpf-2026-marketplace
```

## Manutenção

- Fontes editáveis e changelogs: `Cowork - IRPF 2026\DeCripto_Skills_Update\`
- Ao atualizar uma skill, suba a `version` em `contador-irpf-2026/.claude-plugin/plugin.json`, faça commit/push e reinstale.
- Vigilância normativa mensal (tarefa agendada) monitora mudanças de cripto/IRPF e gera changelogs datados.

_Autor: Renato._
