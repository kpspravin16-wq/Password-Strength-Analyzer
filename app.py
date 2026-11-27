import streamlit as st
import re
import math

st.set_page_config(page_title="Password Strength Analyzer", page_icon="🔐", layout="centered")

st.title("🔐 Password Strength Analyzer")
st.write("Check a password's strength and get practical suggestions.")
st.info("For safety, this demo analyzes the password locally in the app and does not save it.")

password = st.text_input("Enter a password to analyze", type="password")

def analyze_password(pw: str):
    checks = {
        "At least 12 characters": len(pw) >= 12,
        "Contains lowercase letters": bool(re.search(r"[a-z]", pw)),
        "Contains uppercase letters": bool(re.search(r"[A-Z]", pw)),
        "Contains numbers": bool(re.search(r"\d", pw)),
        "Contains symbols": bool(re.search(r"[^A-Za-z0-9]", pw)),
        "Not a common/simple pattern": not bool(re.search(
            r"(password|123456|qwerty|letmein|admin)", pw.lower()
        )),
    }

    score = sum(checks.values())
    suggestions = [f"Add this: {name.lower()}." for name, passed in checks.items() if not passed]

    if len(pw) < 8:
        level, color = "Very weak", "🔴"
    elif score <= 2:
        level, color = "Weak", "🟠"
    elif score <= 4:
        level, color = "Medium", "🟡"
    else:
        level, color = "Strong", "🟢"

    # Rough estimate only; this is not a crack-time calculator.
    charset = 0
    if re.search(r"[a-z]", pw): charset += 26
    if re.search(r"[A-Z]", pw): charset += 26
    if re.search(r"\d", pw): charset += 10
    if re.search(r"[^A-Za-z0-9]", pw): charset += 32
    entropy = len(pw) * math.log2(charset) if charset else 0

    return checks, level, color, suggestions, entropy

if password:
    checks, level, color, suggestions, entropy = analyze_password(password)
    st.subheader(f"{color} Strength: {level}")
    st.progress(sum(checks.values()) / len(checks))
    st.write("**Security checks**")
    for label, passed in checks.items():
        st.write(("✅ " if passed else "❌ ") + label)

    st.write(f"**Estimated character-set entropy:** {entropy:.1f} bits")
    st.caption("This is a rough educational estimate, not a guarantee of real-world security.")

    if suggestions:
        st.write("**Suggestions**")
        for suggestion in suggestions:
            st.write("• " + suggestion)
    else:
        st.success("Good work! Your password meets all checks.")

st.divider()
st.caption("Tip: Use a unique passphrase or a password manager-generated password for each account.")
