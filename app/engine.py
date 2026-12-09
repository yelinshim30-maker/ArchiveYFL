import re, unicodedata, hashlib
from collections import Counter
from .taxonomy import VOCABULARY, PALETTE, RELATIONS

def normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text).lower().replace("\u00a0", " ")

def sha256(text: str) -> str: return hashlib.sha256(text.encode("utf-8")).hexdigest()

def score_keywords(text: str):
    """Deterministic, local, explainable extractor. No LLM/API is used."""
    normalized = normalize(text)
    scored = []
    for label, field, aliases in VOCABULARY:
        hits = sum(len(re.findall(re.escape(normalize(alias)), normalized)) for alias in aliases)
        if hits:
            # longer aliases contribute modestly more; headings naturally get counted in text
            specificity = max(len(normalize(a).replace(" ", "")) for a in aliases) / 20
            scored.append({"label": label, "field": field, "score": round(hits * (1 + specificity), 3)})
    # Core and supporting terms share the fixed document-level cap of five.
    return sorted(scored, key=lambda x: (-x["score"], x["label"]))[:5]

def infer_edges(keywords):
    labels = [k["label"] for k in keywords]
    edges=[]
    for i, left in enumerate(labels):
        for right in labels[i+1:]:
            relation = RELATIONS.get(frozenset((left,right)), "co_occurs")
            edges.append({"source":left,"target":right,"relation":relation})
    return edges

def graph_from_documents(document_rows, minimum_frequency=2):
    counts=Counter(k["label"] for d in document_rows for k in d["keywords"])
    nodes={}
    edges={}
    for d in document_rows:
        visible=[k for k in d["keywords"] if counts[k["label"]] >= minimum_frequency]
        for k in visible:
            nodes[k["label"]] = {**k, "count":counts[k["label"]], "color": PALETTE[k["field"]]}
        for e in infer_edges(visible):
            key=(e["source"],e["target"],e["relation"])
            edges[key]={**e,"weight":edges.get(key,{"weight":0})["weight"]+1}
    return {"nodes":list(nodes.values()),"edges":list(edges.values())}
