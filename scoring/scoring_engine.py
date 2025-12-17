KEYWORDS = [
    "liver toxicity",
    "dili",
    "3d cell culture",
    "hepatic",
    "organ-on-chip"
]

HUBS = ["Boston", "Cambridge", "Basel", "Bay Area"]

def calculate_score(row):
    # 🔒 Force row into safe dict
    row = dict(row)

    score = 0

    title = str(row.get("title", "")).lower()
    funding = str(row.get("funding_stage", ""))
    person_loc = str(row.get("person_location", ""))
    hq = str(row.get("company_hq", ""))
    paper_flag = str(row.get("published_recent_paper", ""))
    keywords_text = str(row.get("paper_keywords", "")).lower()

    # Role fit
    if any(x in title for x in ["director", "head", "vp"]):
        score += 30

    # Funding intent
    if funding in ["Series A", "Series B", "IPO"]:
        score += 20

    # Technographics
    if str(row.get("uses_invitro", "")) == "Yes":
        score += 15

    if str(row.get("open_to_nams", "")) == "Yes":
        score += 10

    # Location hub
    if person_loc in HUBS or hq in HUBS:
        score += 10

    # Scientific intent
    if paper_flag == "Yes":
        score += 25

    # Keyword boost
    for kw in KEYWORDS:
        if kw in keywords_text:
            score += 5

    # ✅ GUARANTEE SINGLE INTEGER
    return int(min(score, 100))
