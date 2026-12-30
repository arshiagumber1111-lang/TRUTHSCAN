
import re


# -----------------------------------------
# TRUTHSCAN NEWS ANALYSIS ENGINE
# -----------------------------------------

SENSATIONAL_WORDS = [
    "shocking",
    "unbelievable",
    "miracle",
    "secret",
    "exposed",
    "breaking",
    "viral",
    "incredible",
    "destroyed",
    "disaster",
]

URGENT_PHRASES = [
    "share immediately",
    "forward this message",
    "share before it gets deleted",
    "the media is hiding",
    "they don't want you to know",
    "wake up everyone",
]

UNVERIFIED_CLAIMS = [
    "100% guaranteed",
    "everyone knows",
    "without any doubt",
    "scientists confirm",
    "experts say",
    "sources claim",
]


def analyze_news(text):

    if not isinstance(text, str) or not text.strip():
        return {
            "status": "Invalid",
            "risk_score": 0,
            "indicators": [],
            "explanation": "Please enter some news content."
        }

    content = text.strip()
    lower_text = content.lower()

    indicators = []
    risk_score = 0

    # ---------------------------------
    # 1. Sensational language detection
    # ---------------------------------

    found_words = [
        word for word in SENSATIONAL_WORDS
        if re.search(r"\b" + re.escape(word) + r"\b", lower_text)
    ]

    if found_words:
        risk_score += min(len(found_words) * 5, 20)

        indicators.append({
            "type": "Sensational Language",
            "details": "Detected words: " + ", ".join(found_words)
        })

    # ---------------------------------
    # 2. Urgent sharing language
    # ---------------------------------

    found_urgent = [
        phrase for phrase in URGENT_PHRASES
        if phrase in lower_text
    ]

    if found_urgent:
        risk_score += min(len(found_urgent) * 10, 25)

        indicators.append({
            "type": "Urgent Sharing Language",
            "details": "Detected phrases: " + ", ".join(found_urgent)
        })

    # ---------------------------------
    # 3. Unverified claim language
    # ---------------------------------

    found_claims = [
        phrase for phrase in UNVERIFIED_CLAIMS
        if phrase in lower_text
    ]

    if found_claims:
        risk_score += min(len(found_claims) * 7, 20)

        indicators.append({
            "type": "Unsupported Claim Language",
            "details": "Detected phrases: " + ", ".join(found_claims)
        })

    # ---------------------------------
    # 4. Excessive capital letters
    # ---------------------------------

    letters = [char for char in content if char.isalpha()]

    if len(letters) >= 20:

        uppercase_ratio = (
            sum(char.isupper() for char in letters) / len(letters)
        )

        if uppercase_ratio > 0.35:
            risk_score += 10

            indicators.append({
                "type": "Excessive Capitalization",
                "details": "Unusually high use of capital letters."
            })

    # ---------------------------------
    # 5. Excessive punctuation
    # ---------------------------------

    if re.search(r"!{2,}|\?{2,}", content):

        risk_score += 10

        indicators.append({
            "type": "Excessive Punctuation",
            "details": "Repeated exclamation or question marks detected."
        })

    # ---------------------------------
    # 6. Missing source references
    # ---------------------------------

    source_patterns = [
        r"https?://\S+",
        r"\baccording to\b",
        r"\breported by\b",
        r"\bsource:\b",
        r"\bcited by\b",
    ]

    has_source_reference = any(
        re.search(pattern, lower_text)
        for pattern in source_patterns
    )

    if not has_source_reference:
        risk_score += 10

        indicators.append({
            "type": "No Visible Source Reference",
            "details": (
                "No source reference was found in the submitted text. "
                "This does not prove the information is false."
            )
        })

    # ---------------------------------
    # 7. Final risk indicator
    # ---------------------------------

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        status = "High Risk Indicators"

    elif risk_score >= 25:
        status = "Moderate Risk Indicators"

    else:
        status = "Low Risk Indicators"

    if not indicators:
        explanation = (
            "No major suspicious language indicators were detected. "
            "This does not establish that the news is authentic."
        )

    else:
        explanation = (
            f"{len(indicators)} types of potential warning indicators "
            "were identified. Further verification is recommended."
        )

    return {
        "status": status,
        "risk_score": risk_score,
        "indicators": indicators,
        "explanation": explanation
    }
