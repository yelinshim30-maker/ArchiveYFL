import re, unicodedata, hashlib
from collections import Counter
from .taxonomy import VOCABULARY, PALETTE, RELATIONS

# Geographic references are context, not finance-concept nodes.  They are never
# returned as document keywords or graph nodes, including records uploaded before
# this rule was introduced.
COUNTRY_LABELS = {"\ud55c\uad6d", "\ubbf8\uad6d"}

def normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text).lower().replace("\u00a0", " ")

def sha256(text: str) -> str: return hashlib.sha256(text.encode("utf-8")).hexdigest()

def score_keywords(text: str):
    """Deterministic, local, explainable extractor. No LLM/API is used."""
    normalized = normalize(text)
    scored = []
    for label, field, aliases in VOCABULARY:
        if label in COUNTRY_LABELS:
            continue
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
    counts=Counter(k["label"] for d in document_rows for k in d["keywords"] if k["label"] not in COUNTRY_LABELS)
    nodes={}
    edges={}
    for d in document_rows:
        visible=[k for k in d["keywords"] if k["label"] not in COUNTRY_LABELS and counts[k["label"]] >= minimum_frequency]
        for k in visible:
            nodes[k["label"]] = {**k, "count":counts[k["label"]], "color": PALETTE[k["field"]]}
        for e in infer_edges(visible):
            key=(e["source"],e["target"],e["relation"])
            edges[key]={**e,"weight":edges.get(key,{"weight":0})["weight"]+1}
    # A document's five keywords would otherwise form a dense clique. Keep all
    # explicitly modelled semantic relationships, then allow only the strongest
    # repeated co-occurrences (two per node) as contextual links.
    semantic=[edge for edge in edges.values() if edge["relation"] != "co_occurs"]
    contextual=[edge for edge in edges.values() if edge["relation"] == "co_occurs" and edge["weight"] >= 3]
    contextual.sort(key=lambda edge:(-edge["weight"], edge["source"], edge["target"]))
    degree=Counter()
    retained=list(semantic)
    for edge in contextual:
        if degree[edge["source"]] >= 2 or degree[edge["target"]] >= 2:
            continue
        retained.append(edge)
        degree[edge["source"]] += 1
        degree[edge["target"]] += 1
    return {"nodes":list(nodes.values()),"edges":retained}
