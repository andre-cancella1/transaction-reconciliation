# Conciliação de Transações

Projeto didático em Python que filtra, valida, processa e ordena transações financeiras. O código demonstra conceitos de programação funcional e cálculos monetários seguros usando apenas a biblioteca padrão.

## Funcionalidades

- Filtra transações aprovadas.
- Exige valor mínimo de R$ 10,00.
- Aceita os métodos de pagamento `pix` e `cartao`.
- Aplica as taxas configuradas:
  - PIX: 1%
  - Cartão: 4%
- Normaliza nomes de clientes.
- Usa `Decimal` em vez de ponto flutuante.
- Arredonda valores líquidos para centavos com `ROUND_HALF_UP`.
- Ordena as transações do maior para o menor valor líquido.
- Exibe o extrato de conciliação e o faturamento líquido total.

## Requisitos

- Python 3
- Nenhuma dependência externa

## Estrutura do Projeto

```text
.
├── transaction.py
└── README.md
```

## Como Executar

Na pasta do projeto, execute:

```bash
python transaction.py
```

## Exemplo de Saída

```text
--- Starting operation: reconcile_batch ---
--- Finishing operation: reconcile_batch ---
=== RECONCILIATION STATEMENT ===
1º | TX05 | Carlos Eduardo | CARTAO | R$ 2016.00
2º | TX01 | André Silva | PIX | R$ 1485.00
3º | TX02 | Maria Clara | CARTAO | R$ 307.68

Total Net Revenue: R$ 3808.68
```

## Conceitos Demonstrados

- Pipeline de funções com `reduce`.
- Aplicação parcial de funções com `functools.partial`.
- Decoradores e preservação de metadados com `functools.wraps`.
- Registro seguro de exceções com `try/finally`.
- Valores monetários precisos com `Decimal`.
- Conversão e validação segura dos valores das transações.

## Publicação no GitHub

```bash
git init
git add README.md transaction.py
git commit -m "feat: add transaction reconciliation script"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
git push -u origin main
```

Substitua `SEU-USUARIO` e `SEU-REPOSITORIO` pelos dados da sua conta e repositório no GitHub.
