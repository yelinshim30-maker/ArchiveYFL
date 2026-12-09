from app.engine import score_keywords, graph_from_documents

def test_keyword_cap_and_presence_only():
    terms=score_keywords('미국 연준의 기준금리와 채권 금리, 환율, M&A, 리츠, 비트코인')
    assert len(terms) == 5
    assert all(x['label'] != '반도체' for x in terms)

def test_graph_requires_two_documents():
    docs=[{'keywords':[{'label':'금리','field':'Macro','score':1},{'label':'채권','field':'Capital Markets','score':1}]},{'keywords':[{'label':'금리','field':'Macro','score':1}]}]
    graph=graph_from_documents(docs)
    assert [x['label'] for x in graph['nodes']] == ['금리']
