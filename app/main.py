import os, re, uuid, hashlib
from datetime import datetime, timezone
from pathlib import Path
import fitz
from fastapi import FastAPI, UploadFile, File, HTTPException, Request, Depends
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from passlib.context import CryptContext
from .config import STATIC, UPLOADS, MAX_UPLOAD_BYTES, SECRET_KEY, ADMIN_USERNAME, ADMIN_PASSWORD
from .db import init_db, connect
from .engine import score_keywords, sha256, graph_from_documents, COUNTRY_LABELS
from .taxonomy import PALETTE

pwd=CryptContext(schemes=["bcrypt"], deprecated="auto")
app=FastAPI(title="YFL Archive", docs_url=None, redoc_url=None)
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY, https_only=False, same_site="lax")
app.mount("/static", StaticFiles(directory=STATIC), name="static")

@app.on_event("startup")
def startup(): init_db()

def now(): return datetime.now(timezone.utc).isoformat()
def clean_name(name): return re.sub(r"[^A-Za-z0-9\uac00-\ud7a3._ -]", "_", Path(name).name)
def require_admin(request: Request):
    if not request.session.get("admin"): raise HTTPException(401,"Administrator login required")

@app.get("/")
def home(): return FileResponse(STATIC / "index.html")

@app.get("/admin")
def admin(): return FileResponse(STATIC / "admin.html")

@app.post("/api/auth/login")
async def login(request: Request):
    body=await request.json()
    valid = body.get("username")==ADMIN_USERNAME and body.get("password")==ADMIN_PASSWORD
    if not valid: raise HTTPException(401,"Invalid credentials")
    request.session["admin"] = True
    return {"ok":True}
@app.post("/api/auth/logout")
def logout(request: Request): request.session.clear(); return {"ok":True}
@app.get("/api/auth/me")
def me(request: Request): return {"admin":bool(request.session.get("admin"))}

@app.get("/api/documents")
def documents():
    with connect() as con:
        docs=[]
        for d in con.execute("SELECT * FROM documents ORDER BY id DESC"):
            keys=con.execute("""SELECT k.label,k.field,k.color,dk.score FROM document_keywords dk JOIN keywords k ON k.id=dk.keyword_id WHERE dk.document_id=? ORDER BY dk.rank""",(d["id"],)).fetchall()
            docs.append({**dict(d),"keywords":[dict(k) for k in keys if k["label"] not in COUNTRY_LABELS]})
    return docs

@app.get("/api/graph")
def graph(): return graph_from_documents(documents())

async def ingest_pdf(file: UploadFile):
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf": raise ValueError("PDF files only")
    content=await file.read()
    if not content or len(content)>MAX_UPLOAD_BYTES: raise ValueError("Empty file or size limit exceeded")
    try:
        pdf=fitz.open(stream=content,filetype="pdf")
        text="\n".join(page.get_text() for page in pdf)
        pdf.close()
    except Exception: raise ValueError("Unreadable or encrypted PDF")
    if len(text.strip()) < 20: raise ValueError("No extractable text: OCR the PDF before upload")
    digest=sha256(text)
    extracted=score_keywords(text)
    stored=f"{uuid.uuid4().hex}.pdf"; (UPLOADS/stored).write_bytes(content)
    title=Path(clean_name(file.filename)).stem
    with connect() as con:
        duplicate=con.execute("SELECT id FROM documents WHERE text_hash=?",(digest,)).fetchone()
        if duplicate:
            (UPLOADS/stored).unlink(missing_ok=True); raise ValueError("Duplicate document")
        cur=con.execute("INSERT INTO documents(title,original_name,stored_name,uploaded_at,text_hash) VALUES(?,?,?,?,?)",(title,clean_name(file.filename),stored,now(),digest))
        doc_id=cur.lastrowid
        for rank,k in enumerate(extracted,1):
            con.execute("INSERT INTO keywords(label,field,color) VALUES(?,?,?) ON CONFLICT(label) DO NOTHING",(k["label"],k["field"],PALETTE[k["field"]]))
            kid=con.execute("SELECT id FROM keywords WHERE label=?",(k["label"],)).fetchone()[0]
            con.execute("INSERT INTO document_keywords VALUES(?,?,?,?)",(doc_id,kid,k["score"],rank))
        con.execute("INSERT INTO audit_log(event,detail,created_at) VALUES(?,?,?)",("upload",clean_name(file.filename),now()))
    return {"id":doc_id,"filename":clean_name(file.filename),"keywords":extracted}

@app.post("/api/upload", dependencies=[Depends(require_admin)])
async def upload(files: list[UploadFile]=File(...)):
    if not files: raise HTTPException(400,"Select at least one PDF")
    if len(files) > 30: raise HTTPException(400,"Upload at most 30 PDFs per batch")
    uploaded=[]; failed=[]
    for file in files:
        try: uploaded.append(await ingest_pdf(file))
        except ValueError as error: failed.append({"filename":clean_name(file.filename or "unknown"),"reason":str(error)})
    return {"uploaded":uploaded,"failed":failed,"message":"Batch upload completed"}

@app.delete("/api/documents/{document_id}", dependencies=[Depends(require_admin)])
def delete(document_id:int):
    with connect() as con:
        row=con.execute("SELECT stored_name FROM documents WHERE id=?",(document_id,)).fetchone()
        if not row: raise HTTPException(404,"Document not found")
        (UPLOADS/row["stored_name"]).unlink(missing_ok=True)
        con.execute("DELETE FROM documents WHERE id=?",(document_id,)); con.execute("INSERT INTO audit_log(event,detail,created_at) VALUES(?,?,?)",("delete",str(document_id),now()))
    return {"ok":True}
