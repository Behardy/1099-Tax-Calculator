def calculate_from_multiple(incomes, checks_per_year):
    total_income = sum(i["amount"] for i in incomes)
    total_expenses = sum(i["expenses"] for i in incomes)

    net_income = total_income - total_expenses

    se_tax = net_income * 0.9235 * 0.153
    adjusted_income = net_income - (se_tax / 2)

    if adjusted_income <= 11000:
        federal_tax = adjusted_income * 0.10
    elif adjusted_income <= 44725:
        federal_tax = 11000 * 0.10 + (adjusted_income - 11000) * 0.12
    else:
        federal_tax = 11000 * 0.10 + (44725 - 11000) * 0.12 + (adjusted_income - 44725) * 0.22

    total_tax = se_tax + federal_tax

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "total_tax": total_tax,
        "tax_per_check": total_tax / checks_per_year
    }
