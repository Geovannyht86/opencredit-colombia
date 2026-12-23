"""Simulación educativa de crédito en COP, sin datos personales."""
from decimal import Decimal, localcontext, ROUND_HALF_UP
import re

def number(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,12}(\.[0-9]{1,6})?", value):
        raise ValueError("Use un número decimal positivo sin separadores")
    return Decimal(value)

def simulate(principal: str, annual_rate: str, months: int, fee: str = "0", insurance: str = "0"):
    p, rate, f, s = map(number, (principal, annual_rate, fee, insurance))
    if type(months) is not int or not 1 <= months <= 120 or p <= 0 or f >= p or rate > 1000:
        raise ValueError("Condiciones fuera del rango admitido")
    with localcontext() as ctx:
        ctx.prec = 50
        i = (1 + rate / 100) ** (Decimal(1) / 12) - 1
        q = p / months if not i else p * i / (1 - (1+i)**(-months))
        total = (q+s)*months
        def money(x):
            return x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return {"net": money(p-f), "payment": money(q+s), "total": money(total),
                "cost": money(total-p+f), "interest": money(q*months-p)}

def affordability(income: str, essentials: str, existing: str, payment: str):
    a,b,c,d = map(number,(income,essentials,existing,payment))
    remaining = a-b-c-d
    return {"remaining": remaining, "deficit": remaining < 0,
            "warning": "No hay margen suficiente" if remaining <= 0 else "Margen positivo no garantiza capacidad de pago"}
