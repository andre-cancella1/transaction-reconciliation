from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from functools import reduce, partial, wraps

# Explicit table of accepted methods and exact Decimal fees
FEES = {
    "pix": Decimal("0.01"),
    "cartao": Decimal("0.04"),
}
CENTS = Decimal("0.01")

transactions = [
    {"id": "TX01", "cliente": "  aNdRé sIlVa ", "valor": "1500.00", "metodo": "pix",    "aprovada": True},
    {"id": "TX02", "cliente": "mArIa cLaRa",    "valor": "320.50",  "metodo": "cartao", "aprovada": True},
    {"id": "TX03", "cliente": "jOãO pEdRo",     "valor": "800.00",  "metodo": "pix",    "aprovada": False}, # Recusada
    {"id": "TX04", "cliente": "  bIa cOsTa  ",  "valor": "-50.00",  "metodo": "pix",    "aprovada": True},  # Negativo
    {"id": "TX05", "cliente": "cArLoS eDuArDo", "valor": "2100.00", "metodo": "cartao", "aprovada": True},
    {"id": "TX06", "cliente": "lUcAs mElO",     "aprovada": True},                                        # Sem valor
    {"id": "TX07", "cliente": "rAfAeL sOuZa",   "valor": "500.00",  "metodo": "boleto", "aprovada": True},  # Método inválido
    {"id": "TX08", "cliente": "pAuLa lImA",     "valor": None,      "metodo": "pix",    "aprovada": True},  # Tipo inválido
]

def pipe(initial_value, *functions):
    return reduce(lambda accumulator, func: func(accumulator), functions, initial_value)

def audit(original_function):
    @wraps(original_function)  # Preserves __name__ and metadata from the original function
    def new_function(*args, **kwargs):
        print(f"--- Starting operation: {original_function.__name__} ---")
        try:
            return original_function(*args, **kwargs)
        finally:
            # Ensures the operation is logged even if an exception occurs
            print(f"--- Finishing operation: {original_function.__name__} ---")
    return new_function

def parse_decimal(value):
    """Safely converts a value to finite Decimal, or returns None if invalid."""
    if isinstance(value, bool) or value is None:
        return None
    try:
        dec = Decimal(str(value))
        return dec if dec.is_finite() else None
    except (InvalidOperation, ValueError):
        return None

def is_transaction_valid(tx, min_amount=Decimal("10.00"), allowed_methods=FEES):
    if tx.get("aprovada") is not True:
        return False
    if tx.get("metodo") not in allowed_methods:
        return False
    amount = parse_decimal(tx.get("valor"))
    return amount is not None and amount >= min_amount

def process_transaction(tx, fees=FEES):
    raw_amount = parse_decimal(tx.get("valor"))
    fee = fees[tx["metodo"]]
    net_amount = (raw_amount * (Decimal("1") - fee)).quantize(CENTS, rounding=ROUND_HALF_UP)

    return {
        **tx,
        "cliente": str(tx.get("cliente", "")).strip().title(),
        "net_amount": max(Decimal("0.00"), net_amount),
    }

filter_valid = partial(filter, partial(is_transaction_valid, min_amount=Decimal("10.00"), allowed_methods=FEES))
calculate_net_amounts = partial(map, partial(process_transaction, fees=FEES))
sort_by_amount = partial(sorted, key=lambda tx: tx.get("net_amount", Decimal("0.00")), reverse=True)

@audit
def reconcile_batch(data):
    return pipe(data, filter_valid, calculate_net_amounts, sort_by_amount)

def show_reconciliation_statement(transactions):
    lines = "\n".join(
        f"{position}º | {tx.get('id', 'N/A')} | {tx.get('cliente', 'Unknown')} | {tx.get('metodo', '').upper()} | R$ {tx.get('net_amount', Decimal('0.00')):.2f}"
        for position, tx in enumerate(transactions, start=1)
    )
    total_revenue = sum((tx.get("net_amount", Decimal("0.00")) for tx in transactions), Decimal("0.00"))

    print("=== RECONCILIATION STATEMENT ===")
    print(lines)
    print(f"\nTotal Net Revenue: R$ {total_revenue:.2f}")

result = reconcile_batch(transactions)
show_reconciliation_statement(result)
