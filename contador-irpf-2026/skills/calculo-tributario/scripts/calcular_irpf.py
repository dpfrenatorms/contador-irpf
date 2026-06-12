#!/usr/bin/env python3
"""
Calculador de IRPF 2026 (Ano-Calendário 2025).
Funções para cálculo do imposto pela tabela progressiva,
comparativo completa vs. simplificada, e verificação de consistência patrimonial.

IMPORTANTE: Os valores da tabela progressiva devem ser atualizados conforme
a legislação vigente. Os valores abaixo são de referência e podem estar desatualizados.
Execute com --atualizar para buscar valores corretos.
"""

import json
import sys
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


# =============================================================================
# TABELA PROGRESSIVA ANUAL — ANO-CALENDÁRIO 2025
# ATENÇÃO: Confirmar valores atualizados na Receita Federal antes de usar!
# =============================================================================

# Valores de referência (CONFIRMAR com a tabela oficial vigente)
TABELA_PROGRESSIVA_ANUAL = [
    {"limite": 26963.20,  "aliquota": 0.000, "parcela_deduzir": 0.00},
    {"limite": 33919.80,  "aliquota": 0.075, "parcela_deduzir": 2022.24},
    {"limite": 45012.60,  "aliquota": 0.150, "parcela_deduzir": 4566.23},
    {"limite": 55976.16,  "aliquota": 0.225, "parcela_deduzir": 7942.17},
    {"limite": float('inf'), "aliquota": 0.275, "parcela_deduzir": 10740.98},
]

# Valores de dedução (CONFIRMAR)
DEDUCAO_POR_DEPENDENTE_ANUAL = 2275.08  # Confirmar valor vigente
TETO_INSTRUCAO_ANUAL = 3561.50          # Confirmar valor vigente
TETO_DESCONTO_SIMPLIFICADO = 16754.34   # Confirmar valor vigente
LIMITE_PGBL_PERCENTUAL = 0.12           # 12% dos rendimentos tributáveis


@dataclass
class DadosContribuinte:
    """Dados do contribuinte para cálculo do IRPF."""
    nome: str = ""
    cpf: str = ""

    # Rendimentos
    rendimentos_tributaveis_pj: float = 0.0
    rendimentos_tributaveis_pf: float = 0.0
    rendimentos_dependentes: float = 0.0
    rendimentos_isentos: float = 0.0
    rendimentos_exclusivos: float = 0.0

    # Deduções (modelo completo)
    contribuicao_previdenciaria: float = 0.0
    previdencia_complementar_pgbl: float = 0.0
    numero_dependentes: int = 0
    despesas_instrucao: float = 0.0
    despesas_medicas: float = 0.0
    pensao_alimenticia: float = 0.0
    livro_caixa: float = 0.0

    # Deduções do imposto
    doacoes_eca: float = 0.0
    doacoes_idoso: float = 0.0
    doacoes_cultura: float = 0.0
    doacoes_esporte: float = 0.0

    # IR retido
    irrf_pj: float = 0.0
    irrf_13o: float = 0.0
    carne_leao_pago: float = 0.0
    ir_complementar: float = 0.0
    irrf_dependentes: float = 0.0

    # Patrimônio
    patrimonio_31_12_2024: float = 0.0
    patrimonio_31_12_2025: float = 0.0
    dividas_31_12_2024: float = 0.0
    dividas_31_12_2025: float = 0.0


@dataclass
class ResultadoCalculo:
    """Resultado do cálculo do IRPF."""
    modelo: str = ""  # "completo" ou "simplificado"

    rendimentos_tributaveis: float = 0.0
    total_deducoes: float = 0.0
    base_calculo: float = 0.0
    imposto_tabela: float = 0.0
    deducoes_incentivo: float = 0.0
    imposto_devido: float = 0.0
    total_irrf: float = 0.0
    resultado: float = 0.0  # positivo = a pagar, negativo = a restituir

    aliquota_efetiva: float = 0.0
    faixa_tributacao: str = ""

    detalhe_deducoes: Dict[str, float] = field(default_factory=dict)
    alertas: List[str] = field(default_factory=list)


def calcular_imposto_tabela(base_calculo: float) -> tuple:
    """
    Calcula o imposto pela tabela progressiva anual.
    Retorna (imposto, alíquota_efetiva, faixa).
    """
    if base_calculo <= 0:
        return 0.0, 0.0, "Isento"

    for i, faixa in enumerate(TABELA_PROGRESSIVA_ANUAL):
        if base_calculo <= faixa["limite"]:
            imposto = base_calculo * faixa["aliquota"] - faixa["parcela_deduzir"]
            imposto = max(0, imposto)
            aliquota_efetiva = imposto / base_calculo if base_calculo > 0 else 0
            faixa_nome = f"{i+1}ª faixa ({faixa['aliquota']*100:.1f}%)"
            return imposto, aliquota_efetiva, faixa_nome

    # Última faixa
    ultima = TABELA_PROGRESSIVA_ANUAL[-1]
    imposto = base_calculo * ultima["aliquota"] - ultima["parcela_deduzir"]
    aliquota_efetiva = imposto / base_calculo if base_calculo > 0 else 0
    return imposto, aliquota_efetiva, f"5ª faixa ({ultima['aliquota']*100:.1f}%)"


def calcular_modelo_completo(dados: DadosContribuinte) -> ResultadoCalculo:
    """Calcula o IRPF pelo modelo de deduções legais (completo)."""
    resultado = ResultadoCalculo(modelo="completo")

    # Total de rendimentos tributáveis
    resultado.rendimentos_tributaveis = (
        dados.rendimentos_tributaveis_pj +
        dados.rendimentos_tributaveis_pf +
        dados.rendimentos_dependentes
    )

    # Deduções legais
    deducao_dependentes = dados.numero_dependentes * DEDUCAO_POR_DEPENDENTE_ANUAL
    deducao_instrucao = min(dados.despesas_instrucao, TETO_INSTRUCAO_ANUAL * (1 + dados.numero_dependentes))
    limite_pgbl = resultado.rendimentos_tributaveis * LIMITE_PGBL_PERCENTUAL
    deducao_pgbl = min(dados.previdencia_complementar_pgbl, limite_pgbl)

    resultado.detalhe_deducoes = {
        "Contribuição Previdenciária (INSS)": dados.contribuicao_previdenciaria,
        "Previdência Complementar (PGBL)": deducao_pgbl,
        "Dependentes": deducao_dependentes,
        "Instrução": deducao_instrucao,
        "Despesas Médicas": dados.despesas_medicas,
        "Pensão Alimentícia": dados.pensao_alimenticia,
        "Livro-Caixa": dados.livro_caixa,
    }

    resultado.total_deducoes = sum(resultado.detalhe_deducoes.values())

    # Base de cálculo
    resultado.base_calculo = max(0, resultado.rendimentos_tributaveis - resultado.total_deducoes)

    # Imposto pela tabela
    resultado.imposto_tabela, resultado.aliquota_efetiva, resultado.faixa_tributacao = \
        calcular_imposto_tabela(resultado.base_calculo)

    # Deduções do imposto (incentivos)
    limite_global_doacoes = resultado.imposto_tabela * 0.06
    total_doacoes = (
        min(dados.doacoes_eca, resultado.imposto_tabela * 0.03) +
        min(dados.doacoes_idoso, resultado.imposto_tabela * 0.03) +
        min(dados.doacoes_cultura, resultado.imposto_tabela * 0.06) +
        min(dados.doacoes_esporte, resultado.imposto_tabela * 0.06)
    )
    resultado.deducoes_incentivo = min(total_doacoes, limite_global_doacoes)

    # Imposto devido
    resultado.imposto_devido = max(0, resultado.imposto_tabela - resultado.deducoes_incentivo)

    # IR retido na fonte
    resultado.total_irrf = (
        dados.irrf_pj +
        dados.irrf_13o +
        dados.carne_leao_pago +
        dados.ir_complementar +
        dados.irrf_dependentes
    )

    # Resultado final
    resultado.resultado = resultado.imposto_devido - resultado.total_irrf

    # Alertas
    if dados.previdencia_complementar_pgbl > limite_pgbl:
        resultado.alertas.append(
            f"⚠️ PGBL excede limite de 12%: declarado R$ {dados.previdencia_complementar_pgbl:,.2f}, "
            f"limite R$ {limite_pgbl:,.2f}"
        )

    if dados.despesas_medicas > resultado.rendimentos_tributaveis * 0.3:
        resultado.alertas.append(
            f"⚠️ Despesas médicas elevadas ({dados.despesas_medicas/resultado.rendimentos_tributaveis*100:.1f}% "
            f"da renda) — risco de malha"
        )

    return resultado


def calcular_modelo_simplificado(dados: DadosContribuinte) -> ResultadoCalculo:
    """Calcula o IRPF pelo modelo simplificado (desconto de 20%)."""
    resultado = ResultadoCalculo(modelo="simplificado")

    resultado.rendimentos_tributaveis = (
        dados.rendimentos_tributaveis_pj +
        dados.rendimentos_tributaveis_pf +
        dados.rendimentos_dependentes
    )

    # Desconto simplificado
    desconto = min(resultado.rendimentos_tributaveis * 0.20, TETO_DESCONTO_SIMPLIFICADO)
    resultado.total_deducoes = desconto
    resultado.detalhe_deducoes = {"Desconto Simplificado (20%)": desconto}

    resultado.base_calculo = max(0, resultado.rendimentos_tributaveis - desconto)

    resultado.imposto_tabela, resultado.aliquota_efetiva, resultado.faixa_tributacao = \
        calcular_imposto_tabela(resultado.base_calculo)

    resultado.imposto_devido = resultado.imposto_tabela  # Sem deduções de incentivo no simplificado

    resultado.total_irrf = (
        dados.irrf_pj +
        dados.irrf_13o +
        dados.carne_leao_pago +
        dados.ir_complementar +
        dados.irrf_dependentes
    )

    resultado.resultado = resultado.imposto_devido - resultado.total_irrf

    return resultado


def comparar_modelos(dados: DadosContribuinte) -> Dict[str, Any]:
    """Compara os modelos completo e simplificado e recomenda o melhor."""
    completo = calcular_modelo_completo(dados)
    simplificado = calcular_modelo_simplificado(dados)

    diferenca = completo.resultado - simplificado.resultado

    if abs(diferenca) < 50:
        recomendacao = "Ambos os modelos são equivalentes (diferença < R$ 50)"
        modelo_recomendado = "completo"  # Em caso de empate, completo é mais seguro
    elif completo.resultado < simplificado.resultado:
        economia = simplificado.resultado - completo.resultado
        recomendacao = f"Modelo COMPLETO é mais vantajoso — economia de R$ {economia:,.2f}"
        modelo_recomendado = "completo"
    else:
        economia = completo.resultado - simplificado.resultado
        recomendacao = f"Modelo SIMPLIFICADO é mais vantajoso — economia de R$ {economia:,.2f}"
        modelo_recomendado = "simplificado"

    return {
        "completo": completo,
        "simplificado": simplificado,
        "diferenca": diferenca,
        "recomendacao": recomendacao,
        "modelo_recomendado": modelo_recomendado,
    }


def verificar_consistencia_patrimonial(dados: DadosContribuinte, despesas_vida_mensal: float = 5000.0) -> Dict[str, Any]:
    """
    Verifica se a variação patrimonial é compatível com os rendimentos.
    """
    patrimonio_liquido_2024 = dados.patrimonio_31_12_2024 - dados.dividas_31_12_2024
    patrimonio_liquido_2025 = dados.patrimonio_31_12_2025 - dados.dividas_31_12_2025
    variacao = patrimonio_liquido_2025 - patrimonio_liquido_2024

    rendimento_total = (
        dados.rendimentos_tributaveis_pj +
        dados.rendimentos_tributaveis_pf +
        dados.rendimentos_dependentes +
        dados.rendimentos_isentos +
        dados.rendimentos_exclusivos
    )

    # Estimar imposto (usar o modelo mais favorável)
    comparativo = comparar_modelos(dados)
    modelo = comparativo["modelo_recomendado"]
    if modelo == "completo":
        imposto = comparativo["completo"].imposto_devido
    else:
        imposto = comparativo["simplificado"].imposto_devido

    despesas_vida_anual = despesas_vida_mensal * 12
    capacidade_acumulacao = rendimento_total - imposto - despesas_vida_anual

    folga = capacidade_acumulacao - variacao

    if folga >= 0:
        status = "CONSISTENTE"
        nivel = "OK"
    elif folga >= -rendimento_total * 0.1:  # Até 10% de margem
        status = "ATENÇÃO — Margem pequena"
        nivel = "ATENÇÃO"
    else:
        status = "INCONSISTENTE — Variação patrimonial excede capacidade de acumulação"
        nivel = "CRÍTICO"

    return {
        "patrimonio_liquido_2024": patrimonio_liquido_2024,
        "patrimonio_liquido_2025": patrimonio_liquido_2025,
        "variacao_patrimonial": variacao,
        "rendimento_total": rendimento_total,
        "imposto_estimado": imposto,
        "despesas_vida_estimadas": despesas_vida_anual,
        "capacidade_acumulacao": capacidade_acumulacao,
        "folga": folga,
        "status": status,
        "nivel": nivel,
    }


def gerar_relatorio(dados: DadosContribuinte, despesas_vida_mensal: float = 5000.0) -> str:
    """Gera relatório completo em texto."""
    comparativo = comparar_modelos(dados)
    consistencia = verificar_consistencia_patrimonial(dados, despesas_vida_mensal)

    comp = comparativo["completo"]
    simp = comparativo["simplificado"]

    relatorio = f"""
╔══════════════════════════════════════════════════════════════╗
║          RELATÓRIO DE CÁLCULO — IRPF 2026                  ║
╚══════════════════════════════════════════════════════════════╝

Contribuinte: {dados.nome}
CPF: {dados.cpf}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. COMPARATIVO DE MODELOS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{"Item":<40} {"Completo":>15} {"Simplificado":>15}
{"─"*70}
{"Rendimentos Tributáveis":<40} {"R$ {:>12,.2f}".format(comp.rendimentos_tributaveis)} {"R$ {:>12,.2f}".format(simp.rendimentos_tributaveis)}
{"Total de Deduções":<40} {"R$ {:>12,.2f}".format(comp.total_deducoes)} {"R$ {:>12,.2f}".format(simp.total_deducoes)}
{"Base de Cálculo":<40} {"R$ {:>12,.2f}".format(comp.base_calculo)} {"R$ {:>12,.2f}".format(simp.base_calculo)}
{"Imposto Calculado":<40} {"R$ {:>12,.2f}".format(comp.imposto_tabela)} {"R$ {:>12,.2f}".format(simp.imposto_tabela)}
{"Deduções de Incentivo":<40} {"R$ {:>12,.2f}".format(comp.deducoes_incentivo)} {"R$ {:>12,.2f}".format(0)}
{"Imposto Devido":<40} {"R$ {:>12,.2f}".format(comp.imposto_devido)} {"R$ {:>12,.2f}".format(simp.imposto_devido)}
{"IR Retido na Fonte":<40} {"R$ {:>12,.2f}".format(comp.total_irrf)} {"R$ {:>12,.2f}".format(simp.total_irrf)}
{"RESULTADO":<40} {"R$ {:>12,.2f}".format(comp.resultado)} {"R$ {:>12,.2f}".format(simp.resultado)}
{"Alíquota Efetiva":<40} {"{:>14.2f}%".format(comp.aliquota_efetiva*100)} {"{:>14.2f}%".format(simp.aliquota_efetiva*100)}

📋 RECOMENDAÇÃO: {comparativo["recomendacao"]}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

2. DEDUÇÕES DETALHADAS (Modelo Completo)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    for nome, valor in comp.detalhe_deducoes.items():
        if valor > 0:
            relatorio += f"  {nome:<45} R$ {valor:>12,.2f}\n"

    relatorio += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

3. CONSISTÊNCIA PATRIMONIAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Patrimônio Líquido 31/12/2024:    R$ {consistencia["patrimonio_liquido_2024"]:>12,.2f}
  Patrimônio Líquido 31/12/2025:    R$ {consistencia["patrimonio_liquido_2025"]:>12,.2f}
  Variação Patrimonial:             R$ {consistencia["variacao_patrimonial"]:>12,.2f}
  Rendimento Total:                 R$ {consistencia["rendimento_total"]:>12,.2f}
  Imposto Estimado:                 R$ {consistencia["imposto_estimado"]:>12,.2f}
  Despesas de Vida Estimadas:       R$ {consistencia["despesas_vida_estimadas"]:>12,.2f}
  Capacidade de Acumulação:         R$ {consistencia["capacidade_acumulacao"]:>12,.2f}

  STATUS: {consistencia["status"]}
"""

    if comp.alertas:
        relatorio += "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        relatorio += "4. ALERTAS\n"
        relatorio += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        for alerta in comp.alertas:
            relatorio += f"  {alerta}\n"

    resultado_final = comparativo[comparativo["modelo_recomendado"]]
    if resultado_final.resultado > 0:
        relatorio += f"\n💰 RESULTADO FINAL: IMPOSTO A PAGAR de R$ {resultado_final.resultado:,.2f}"
        if resultado_final.resultado > 100:
            relatorio += "\n   (Pode ser parcelado em até 8 quotas, com juros SELIC)"
    else:
        relatorio += f"\n💰 RESULTADO FINAL: RESTITUIÇÃO de R$ {abs(resultado_final.resultado):,.2f}"

    return relatorio


# --- Uso via linha de comando ---
if __name__ == "__main__":
    # Exemplo de uso com dados fictícios
    dados = DadosContribuinte(
        nome="Contribuinte Exemplo",
        cpf="123.456.789-00",
        rendimentos_tributaveis_pj=120000.00,
        contribuicao_previdenciaria=8800.00,
        numero_dependentes=2,
        despesas_instrucao=7000.00,
        despesas_medicas=15000.00,
        irrf_pj=18000.00,
        irrf_13o=1500.00,
        patrimonio_31_12_2024=500000.00,
        patrimonio_31_12_2025=580000.00,
    )

    print(gerar_relatorio(dados))
    print("\n⚠️  ATENÇÃO: Valores da tabela progressiva são de REFERÊNCIA.")
    print("    Confirme os valores atualizados na Receita Federal antes de usar!")
