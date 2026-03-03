def calculate_risk(severity: int) -> float:
    # simple starter formula — will upgrade later
    return min(severity * 1.5, 10.0)
