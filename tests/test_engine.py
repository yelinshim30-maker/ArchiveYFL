from app.engine import score_keywords, graph_from_documents

def test_keyword_cap_and_presence_only():
    terms=score_keywords('�̱� ������ ���رݸ��� ä�� �ݸ�, ȯ��, M&A, ����, ��Ʈ����')
    assert len(terms) == 5
    assert all(x['label'] != '�ݵ�ü' for x in terms)

def test_graph_requires_two_documents():
    docs=[{'keywords':[{'label':'�ݸ�','field':'Macro','score':1},{'label':'ä��','field':'Capital Markets','score':1}]},{'keywords':[{'label':'�ݸ�','field':'Macro','score':1}]}]
    graph=graph_from_documents(docs)
    assert [x['label'] for x in graph['nodes']] == ['�ݸ�']
