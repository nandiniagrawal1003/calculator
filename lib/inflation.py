"""Personal inflation calculation logic."""


def compute_personal_rate(spend: dict, pct_change_by_category: dict):
    """
    spend: {category: monthly ₹ amount}
    pct_change_by_category: {category: CPI % change for period}

    Returns (personal_rate: float, contributions: dict[category -> float])
    """
    total = sum(spend.values())
    if total <= 0:
        return 0.0, {}

    contributions = {}
    personal_rate = 0.0
    for cat, amount in spend.items():
        share = amount / total
        change = pct_change_by_category.get(cat, 0.0)
        contribution = share * change
        contributions[cat] = round(contribution, 3)
        personal_rate += contribution

    return round(personal_rate, 2), contributions


def top_contributors(contributions: dict, n: int = 3):
    return sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)[:n]