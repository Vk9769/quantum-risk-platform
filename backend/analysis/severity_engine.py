# backend/analysis/severity_engine.py

def calculate_severity(risk_score: int):

    if risk_score >= 80:
        return {
            "severity": "CRITICAL",
            "badge_color": "RED"
        }

    if risk_score >= 50:
        return {
            "severity": "HIGH",
            "badge_color": "ORANGE"
        }

    if risk_score >= 30:
        return {
            "severity": "MEDIUM",
            "badge_color": "YELLOW"
        }

    return {
        "severity": "LOW",
        "badge_color": "GREEN"
    }