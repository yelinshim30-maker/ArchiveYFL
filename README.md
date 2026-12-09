# YFL Archive

YFL ���� �û� PDF�� ���ÿ��� �з����˻��������ϴ� �淮 ��ī�̺��Դϴ�. FastAPI + SQLite + ���� JavaScript�� �����Ǿ� ���� ��� �����ϸ�, �⺻ ���ۿ� LLM API�� �ʿ����� �ʽ��ϴ�.

## Ȯ�� ��Ģ ����

- ������ Ű���� �ִ� 5��: �ٽɡ��������������� ��� ���� ���ѿ� ���Ե˴ϴ�.
- ���� ���� ���丸 �����ϸ�, ���� ���������� Ű���尡 �ƴմϴ�.
- ������ ���� ���� ������ �������� �ʽ��ϴ�. ���������� ��Ī�� ������ Ž���� ��츸 �����մϴ�.
- ���Ǹ� ���� ���� ������ �ʽ��ϴ�. ���� ������ �ִ� ���� �о��� ������ ����մϴ�.
- �⺻ �׷����� �ּ� 2�� ������ ������ Ű���常 �����մϴ�. ���� �оߴ� DB `keywords.field`���� �����մϴ�.
- �̹� �����ϴ� Ű���峢���� ���踦 �߷��մϴ�. ����� `co_occurs` �Ǵ� ����� ���� �����Դϴ�.

## Windows ����

```powershell
cd yfl-archive
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# .env���� SECRET_KEY�� ������ ��й�ȣ�� �ݵ�� ��ü
uvicorn app.main:app --reload
```

���������� `http://127.0.0.1:8000`�� ���� `/admin`���� �α��� �� PDF�� �ø��ϴ�.

## ���� PDF ����

���� PDF�� �� ����� �ȿ� ���� ���� �ӽ� ������ �Ӵϴ�.

```powershell
$env:PYTHONPATH='.'
python scripts\validate_pdfs.py 'C:\private\yfl-pdfs' --output validation_report.json
pytest -q
```

`validation_report.json`���� ������, ���� ���� ��, �񰡿� SHA-256, Ű����� ó�� ���¸� ��ϵ˴ϴ�. �ΰ� ������ �������� �ʽ��ϴ�. �������� Git�� �ø��� ������.

## ���� �� �

- �ұԸ� ���� ���: Windows PC���� Uvicorn ���� �� ��ȭ���� �缳������ �����մϴ�.
- ���� ȣ���� �ĺ�: Render/Fly.io�� ���� �÷��� ���÷� ��å�� �ٲ�Ƿ�, �ΰ��� ��ȸ PDF�� �ø��� ���� ���á��б� ���� �켱���� ��մϴ�.
- � �� `YFL_SECRET_KEY`, `YFL_ADMIN_PASSWORD`�� �����մϴ�. HTTPS ȯ���̸� `main.py`�� ���� `https_only=True`�� ��ȯ�մϴ�.
- ���ε� ������ `data/uploads/`, DB�� `data/yfl_archive.db`���� ����Ǹ� `.gitignore`�� ���ܵ˴ϴ�. ����� �� �� �׸��� ��ȣȭ�� ���� �����մϴ�.
- ���ǡ����ε� ������ ������ �������� ���ѵǰ�, UUID �������Ȯ����/ũ�� ������PDF �Ľ̡��ߺ� �ؽ� ������ �����մϴ�.

## ��������

- �� ���� ���� `app/taxonomy.py`�� `VOCABULARY`���� �߰��մϴ�. ������ �ڵ� �߷��� �����մϴ�.
- ������ `PALETTE`, �ǹ� ����� `RELATIONS`���� �����մϴ�.
- ������ ���� ������ `app/db.py`�� ���̱׷��̼��� �߰��� �� ���� DB�� ����ϰ� �ݿ��մϴ�.
- ���̺귯�� ������Ʈ: `pip list --outdated` Ȯ�� �� ���� ȯ�濡�� �׽�Ʈ�� �����Ų �� �����մϴ�.

## ����� ���� �� ����

```powershell
git status --ignored
git check-ignore data\uploads\example.pdf .env data\yfl_archive.db
```

PDF, DB, `.env`, ���� ��� �� ZIP�� Ŀ������ ������.
