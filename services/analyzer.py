import re
from datetime import datetime

NUMBER_RE = re.compile(r"[-+]?\d{1,3}(?:[,\s]\d{3})*(?:\.\d+)?|\d+(\.\d+)?")

def _extract_number_from_text_snippet(snippet):
    if not snippet:
        return None
    m = NUMBER_RE.search(snippet.replace("$","").replace("USD","").replace("€",""))
    if not m:
        return None
    try:
        # Remove commas and spaces
        raw = m.group(0).replace(",","").replace(" ","")
        return float(raw)
    except Exception:
        return None

def find_first_number_near_keys(text, keys):
    for key in keys:
        # find line containing key
        idx = text.lower().find(key.lower())
        if idx != -1:
            window = text[idx: idx+200]  # take following 200 chars
            val = _extract_number_from_text_snippet(window)
            if val is not None:
                return val
    return None

def analyze_text_to_json(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    company = lines[0] if lines else None

    revenue = find_first_number_near_keys(text, ["total revenue", "revenue", "net sales"])
    gross_profit = find_first_number_near_keys(text, ["gross profit"])
    net_income = find_first_number_near_keys(text, ["net income", "profit", "net loss"])
    assets = find_first_number_near_keys(text, ["total assets", "assets"])
    liabilities = find_first_number_near_keys(text, ["total liabilities", "liabilities"])
    equity = find_first_number_near_keys(text, ["total shareholders", "shareholders' equity", "equity"])

    result = {
        "company": company,
        "period_start": None,
        "period_end": None,
        "currency": None,
        "income_statement": {
            "revenue": revenue,
            "cost_of_goods_sold": None,
            "gross_profit": gross_profit,
            "operating_expenses": None,
            "net_income": net_income
        },
        "balance_sheet": {
            "assets": assets,
            "liabilities": liabilities,
            "equity": equity
        },
        "summary": "This is an automated extraction using a deterministic parser. For better structured output integrate CrewAI/LLM."
    }
    return result
