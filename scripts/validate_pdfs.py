"""Run only against a local private folder. It never copies source PDFs into the project."""
import argparse, json
from pathlib import Path
import fitz
from app.engine import score_keywords, sha256

def main():
 p=argparse.ArgumentParser();p.add_argument('folder');p.add_argument('--output',default='validation_report.json');a=p.parse_args()
 rows=[]
 for f in sorted(Path(a.folder).glob('*.pdf')):
  try:
   doc=fitz.open(f); text='\n'.join(page.get_text() for page in doc); doc.close()
   rows.append({'file':f.name,'characters':len(text),'text_sha256':sha256(text),'keywords':score_keywords(text),'status':'ok' if text.strip() else 'no_extractable_text'})
  except Exception as e: rows.append({'file':f.name,'status':'error','error':str(e)})
 Path(a.output).write_text(json.dumps({'documents':rows,'count':len(rows)},ensure_ascii=False,indent=2),encoding='utf-8')
 print(f'Validated {len(rows)} PDFs �� {a.output}')
if __name__=='__main__': main()
