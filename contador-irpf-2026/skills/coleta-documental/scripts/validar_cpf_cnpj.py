#!/usr/bin/env python3
"""
Validador de CPF e CNPJ para uso nas skills do IRPF 2026.
Funções utilitárias para validação de dígitos verificadores,
formatação e limpeza de documentos.
"""

import re
from typing import Optional, Tuple


def limpar_documento(doc: str) -> str:
    """Remove caracteres não numéricos de um CPF ou CNPJ."""
    return re.sub(r'[^0-9]', '', doc.strip())


def validar_cpf(cpf: str) -> Tuple[bool, str]:
    """
    Valida um CPF brasileiro.
    Retorna (válido: bool, mensagem: str).
    """
    cpf = limpar_documento(cpf)

    if len(cpf) != 11:
        return False, f"CPF deve ter 11 dígitos, recebeu {len(cpf)}"

    # Rejeitar sequências repetidas
    if cpf == cpf[0] * 11:
        return False, "CPF com todos os dígitos iguais é inválido"

    # Cálculo do primeiro dígito verificador
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    resto = soma % 11
    digito1 = 0 if resto < 2 else 11 - resto

    if int(cpf[9]) != digito1:
        return False, f"Primeiro dígito verificador inválido (esperado {digito1}, recebeu {cpf[9]})"

    # Cálculo do segundo dígito verificador
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    resto = soma % 11
    digito2 = 0 if resto < 2 else 11 - resto

    if int(cpf[10]) != digito2:
        return False, f"Segundo dígito verificador inválido (esperado {digito2}, recebeu {cpf[10]})"

    return True, "CPF válido"


def validar_cnpj(cnpj: str) -> Tuple[bool, str]:
    """
    Valida um CNPJ brasileiro.
    Retorna (válido: bool, mensagem: str).
    """
    cnpj = limpar_documento(cnpj)

    if len(cnpj) != 14:
        return False, f"CNPJ deve ter 14 dígitos, recebeu {len(cnpj)}"

    if cnpj == cnpj[0] * 14:
        return False, "CNPJ com todos os dígitos iguais é inválido"

    # Primeiro dígito verificador
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma = sum(int(cnpj[i]) * pesos1[i] for i in range(12))
    resto = soma % 11
    digito1 = 0 if resto < 2 else 11 - resto

    if int(cnpj[12]) != digito1:
        return False, f"Primeiro dígito verificador inválido"

    # Segundo dígito verificador
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma = sum(int(cnpj[i]) * pesos2[i] for i in range(13))
    resto = soma % 11
    digito2 = 0 if resto < 2 else 11 - resto

    if int(cnpj[13]) != digito2:
        return False, f"Segundo dígito verificador inválido"

    return True, "CNPJ válido"


def formatar_cpf(cpf: str) -> str:
    """Formata CPF no padrão XXX.XXX.XXX-XX."""
    cpf = limpar_documento(cpf)
    if len(cpf) != 11:
        return cpf
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


def formatar_cnpj(cnpj: str) -> str:
    """Formata CNPJ no padrão XX.XXX.XXX/XXXX-XX."""
    cnpj = limpar_documento(cnpj)
    if len(cnpj) != 14:
        return cnpj
    return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"


def detectar_tipo_documento(doc: str) -> Optional[str]:
    """Detecta se é CPF ou CNPJ pelo número de dígitos."""
    doc = limpar_documento(doc)
    if len(doc) == 11:
        return "CPF"
    elif len(doc) == 14:
        return "CNPJ"
    return None


def validar_documento(doc: str) -> Tuple[bool, str, str]:
    """
    Valida um documento (CPF ou CNPJ) automaticamente.
    Retorna (válido: bool, tipo: str, mensagem: str).
    """
    tipo = detectar_tipo_documento(doc)
    if tipo == "CPF":
        valido, msg = validar_cpf(doc)
        return valido, "CPF", msg
    elif tipo == "CNPJ":
        valido, msg = validar_cnpj(doc)
        return valido, "CNPJ", msg
    else:
        return False, "DESCONHECIDO", f"Documento com {len(limpar_documento(doc))} dígitos não é CPF (11) nem CNPJ (14)"


# --- Uso via linha de comando ---
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Uso: python validar_cpf_cnpj.py <documento> [documento2] ...")
        print("Exemplo: python validar_cpf_cnpj.py 123.456.789-09 11.222.333/0001-81")
        sys.exit(1)

    for doc in sys.argv[1:]:
        valido, tipo, msg = validar_documento(doc)
        formatado = formatar_cpf(doc) if tipo == "CPF" else formatar_cnpj(doc) if tipo == "CNPJ" else doc
        status = "✅" if valido else "❌"
        print(f"{status} {tipo}: {formatado} — {msg}")
