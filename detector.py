def detect(url):
    score = 0
    reasons = []

    # Rule 1: HTTP instead of HTTPS
    if url.startswith("http://"):
        score += 2
        reasons.append("Uses HTTP instead of HTTPS")

    # Rule 2: '@' symbol
    if "@" in url:
        score += 2
        reasons.append("Contains @ symbol")

    # Rule 3: Long URL
    if len(url) > 50:
        score += 1
        reasons.append("URL is too long")

    # Rule 4: Too many dots
    if url.count('.') > 3:
        score += 1
        reasons.append("Too many dots in URL")

    # Rule 5: Suspicious keywords
    suspicious_words = ["login", "verify", "bank", "secure", "update"]

    for word in suspicious_words:
        if word in url.lower():
            score += 2
            reasons.append(f"Contains suspicious word: {word}")
            break

    # Final Decision
    if score >= 4:
        result = "PHISHING"
    elif score >= 2:
        result = "SUSPICIOUS"
    else:
        result = "SAFE"

    if str(result).lower() == "safe" and len(reasons) == 0:
     reasons.append("No suspicious patterns detected")

    return result, reasons, score