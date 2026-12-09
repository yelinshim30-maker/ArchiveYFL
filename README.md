# YFL Archive

YFL 내부 시사 PDF를 로컬에서 분류·검색·연결하는 경량 아카이브입니다. FastAPI + SQLite + 순수 JavaScript로 구성되어 무료 운영이 가능하며, 기본 동작에 LLM API가 필요하지 않습니다.

## 확정 규칙 구현

- 문서별 키워드 최대 5개: 핵심·보조·국가명이 모두 같은 제한에 포함됩니다.
- 실제 금융 개념만 저장하며, 가상 기업·사건은 키워드가 아닙니다.
- 본문에 없는 상위 개념을 생성하지 않습니다. 통제어휘의 별칭이 실제로 탐지된 경우만 저장합니다.
- 정의를 별도 노드로 만들지 않습니다. 복합 문서는 최다 점수 분야의 색상을 사용합니다.
- 기본 그래프는 최소 2개 문서에 등장한 키워드만 노출합니다. 세부 분야는 DB `keywords.field`에만 보관합니다.
- 이미 존재하는 키워드끼리만 관계를 추론합니다. 관계는 `co_occurs` 또는 제어된 금융 관계입니다.

## Windows 실행

```powershell
cd yfl-archive
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# .env에서 SECRET_KEY와 관리자 비밀번호를 반드시 교체
uvicorn app.main:app --reload
```

브라우저에서 `http://127.0.0.1:8000`을 열고 `/admin`에서 로그인 후 PDF를 올립니다.

## 실제 PDF 검증

내부 PDF를 이 저장소 안에 넣지 말고 임시 폴더에 둡니다.

```powershell
$env:PYTHONPATH='.'
python scripts\validate_pdfs.py 'C:\private\yfl-pdfs' --output validation_report.json
pytest -q
```

`validation_report.json`에는 문서명, 추출 문자 수, 비가역 SHA-256, 키워드와 처리 상태만 기록됩니다. 민감 원문은 저장하지 않습니다. 보고서도 Git에 올리지 마세요.

## 배포 및 운영

- 소규모 내부 사용: Windows PC에서 Uvicorn 실행 후 방화벽을 사설망으로 제한합니다.
- 무료 호스팅 후보: Render/Fly.io의 무료 플랜은 수시로 정책이 바뀌므로, 민감한 학회 PDF는 올리지 말고 로컬·학교 서버 우선으로 운영합니다.
- 운영 전 `YFL_SECRET_KEY`, `YFL_ADMIN_PASSWORD`를 변경합니다. HTTPS 환경이면 `main.py`의 세션 `https_only=True`로 전환합니다.
- 업로드 원본은 `data/uploads/`, DB는 `data/yfl_archive.db`에만 저장되며 `.gitignore`로 제외됩니다. 백업은 이 두 항목을 암호화해 별도 보관합니다.
- 세션·업로드 접근은 관리자 인증으로 제한되고, UUID 저장명·확장자/크기 검증·PDF 파싱·중복 해시 검증을 적용합니다.

## 유지보수

- 새 금융 용어는 `app/taxonomy.py`의 `VOCABULARY`에만 추가합니다. 임의의 자동 추론은 금지합니다.
- 색상은 `PALETTE`, 의미 관계는 `RELATIONS`에서 관리합니다.
- 데이터 구조 변경은 `app/db.py`에 마이그레이션을 추가한 뒤 기존 DB를 백업하고 반영합니다.
- 라이브러리 업데이트: `pip list --outdated` 확인 후 개발 환경에서 테스트를 통과시킨 뒤 적용합니다.

## 저장소 공개 전 점검

```powershell
git status --ignored
git check-ignore data\uploads\example.pdf .env data\yfl_archive.db
```

PDF, DB, `.env`, 검증 출력 및 ZIP은 커밋하지 마세요.
