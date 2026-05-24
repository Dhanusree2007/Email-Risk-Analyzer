import re
def analyze_email(email_text):
    risk_score = 0
    warnings = []
    # Suspicious keywords
    suspicious_words = [
        "urgent",
        "verify your account",
        "click here",
        "password",
        "bank details",
        "otp",
        "winner",
        "claim prize",
        "limited time"
    ]
    # Check suspicious words
    for word in suspicious_words:
        if word.lower() in email_text.lower():
            risk_score += 1
            warnings.append(f"Suspicious phrase detected: '{word}'")
    # Detect links
    links = re.findall(r'https?://\S+|www\.\S+', email_text)
    if links:
        risk_score += 1
        warnings.append("Email contains links.")
    # Final result
    print("\n--- Email Risk Analysis ---")
    if risk_score >= 5:
        print("Risk Level: HIGH RISK")
    elif risk_score >= 3:
        print("Risk Level: MEDIUM RISK")
    else:
        print("Risk Level: LOW RISK")
    print("\nWarnings:")
    if warnings:
        for warning in warnings:
            print("-", warning)
    else:
        print("No suspicious content detected.")
# User input
email_content = input("Paste email content:\n")
analyze_email(email_content)