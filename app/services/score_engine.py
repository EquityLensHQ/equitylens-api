"""
Takes metrics and outputs score
"""

def compute_equitylens_score(metrics):
    growth = metrics.revenue_growth * 0.3
    profitability = metrics.profit_margin * 0.25
    health = metrics.debt_to_equity * 0.2
    risk = ...

    return {
        "score": 0-100,
        "growth": ...,
        "profitability": ...,
        "risk": ...
    }