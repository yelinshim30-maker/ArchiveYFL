"""Controlled vocabulary: terms are only emitted when explicitly present in a source."""

PALETTE = {
    "Macro": "#0B3558", "Capital Markets": "#007D8A", "Investment Banking": "#B58B35",
    "Alternative Investment": "#6A4C93", "Equity Research": "#A4465E", "Industry": "#486A3D",
}

# label, field, aliases. Country names are included in the same five-keyword cap.
VOCABULARY = [
    ("금리", "Macro", ["금리", "기준금리", "국채금리", "수익률", "sofr", "무위험지표금리"]),
    ("환율", "Macro", ["환율", "원화", "달러", "usdk rw", "usdk rw", "ndf", "외환"]),
    ("인플레이션", "Macro", ["인플레이션", "물가", "cpi"]),
    ("미국", "Macro", ["미국", "u.s.", "united states", "fed", "연준"]),
    ("한국", "Macro", ["한국", "국내", "한은"]),
    ("M&A", "Investment Banking", ["m&a", "인수합병", "합병", "매각", "tender offer", "공개매수"]),
    ("자산유동화", "Investment Banking", ["자산유동화", "abs", "mbs", "유동화"]),
    ("기업가치평가", "Investment Banking", ["valuation", "가치평가", "dcf", "wacc"]),
    ("IPO", "Capital Markets", ["ipo", "기업공개", "상장"]),
    ("채권", "Capital Markets", ["채권", "회사채", "국채", "credit spread", "스프레드"]),
    ("파생상품", "Capital Markets", ["파생", "스왑", "옵션", "선물", "trs"]),
    ("리츠", "Alternative Investment", ["리츠", "reit", "부동산투자신탁"]),
    ("부동산", "Alternative Investment", ["부동산", "오피스", "데이터센터", "pf", "프로젝트파이낸싱"]),
    ("사모펀드", "Alternative Investment", ["pe", "private equity", "사모펀드", "lbo"]),
    ("암호자산", "Capital Markets", ["비트코인", "암호자산", "가상자산", "crypto"]),
    ("주식시장", "Equity Research", ["주식", "코스피", "equity", "주가", "기관투자자"]),
    ("반도체", "Industry", ["반도체", "semiconductor"]),
    ("AI·데이터센터", "Industry", ["ai", "인공지능", "데이터센터", "hvac"]),
    ("보안", "Industry", ["보안", "사이버", "security"]),
]

# Relationships are semantic links between existing controlled terms only.
RELATIONS = {
    frozenset(("금리", "채권")): "affects", frozenset(("환율", "파생상품")): "hedges",
    frozenset(("M&A", "사모펀드")): "uses", frozenset(("부동산", "리츠")): "structures",
    frozenset(("AI·데이터센터", "부동산")): "drives", frozenset(("자산유동화", "채권")): "finances",
}
