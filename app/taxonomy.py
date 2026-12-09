"""Controlled vocabulary: terms are only emitted when explicitly present in a source."""

PALETTE = {
    "Macro": "#0B3558", "Capital Markets": "#007D8A", "Investment Banking": "#B58B35",
    "Alternative Investment": "#6A4C93", "Equity Research": "#A4465E", "Industry": "#486A3D",
}

# label, field, aliases. Country names are included in the same five-keyword cap.
VOCABULARY = [
    ("�ݸ�", "Macro", ["�ݸ�", "���رݸ�", "��ä�ݸ�", "���ͷ�", "sofr", "��������ǥ�ݸ�"]),
    ("ȯ��", "Macro", ["ȯ��", "��ȭ", "�޷�", "usdk rw", "usdk rw", "ndf", "��ȯ"]),
    ("���÷��̼�", "Macro", ["���÷��̼�", "����", "cpi"]),
    ("�̱�", "Macro", ["�̱�", "u.s.", "united states", "fed", "����"]),
    ("�ѱ�", "Macro", ["�ѱ�", "����", "����"]),
    ("M&A", "Investment Banking", ["m&a", "�μ��պ�", "�պ�", "�Ű�", "tender offer", "�����ż�"]),
    ("�ڻ�����ȭ", "Investment Banking", ["�ڻ�����ȭ", "abs", "mbs", "����ȭ"]),
    ("�����ġ��", "Investment Banking", ["valuation", "��ġ��", "dcf", "wacc"]),
    ("IPO", "Capital Markets", ["ipo", "�������", "����"]),
    ("ä��", "Capital Markets", ["ä��", "ȸ��ä", "��ä", "credit spread", "��������"]),
    ("�Ļ���ǰ", "Capital Markets", ["�Ļ�", "����", "�ɼ�", "����", "trs"]),
    ("����", "Alternative Investment", ["����", "reit", "�ε������ڽ�Ź"]),
    ("�ε���", "Alternative Investment", ["�ε���", "���ǽ�", "�����ͼ���", "pf", "������Ʈ���̳���"]),
    ("����ݵ�", "Alternative Investment", ["pe", "private equity", "����ݵ�", "lbo"]),
    ("��ȣ�ڻ�", "Capital Markets", ["��Ʈ����", "��ȣ�ڻ�", "�����ڻ�", "crypto"]),
    ("�ֽĽ���", "Equity Research", ["�ֽ�", "�ڽ���", "equity", "�ְ�", "���������"]),
    ("�ݵ�ü", "Industry", ["�ݵ�ü", "semiconductor"]),
    ("AI�������ͼ���", "Industry", ["ai", "�ΰ�����", "�����ͼ���", "hvac"]),
    ("����", "Industry", ["����", "���̹�", "security"]),
]

# Relationships are semantic links between existing controlled terms only.
RELATIONS = {
    frozenset(("�ݸ�", "ä��")): "affects", frozenset(("ȯ��", "�Ļ���ǰ")): "hedges",
    frozenset(("M&A", "����ݵ�")): "uses", frozenset(("�ε���", "����")): "structures",
    frozenset(("AI�������ͼ���", "�ε���")): "drives", frozenset(("�ڻ�����ȭ", "ä��")): "finances",
}
