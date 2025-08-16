from typing import List, Tuple
from sqlalchemy import select
from sqlalchemy.orm import Session
from .db import init_db, engine, SessionLocal
from .models import Report
from .utils.summarizer import summarize_and_keywords
from .config import SECTOR_KEYWORDS
from .spiders.kiep import crawl_kiep
from .spiders.kiet import crawl_kiet
from .spiders.kdi import crawl_kdi
from .spiders.oecd import crawl_oecd
from .spiders.worldbank import crawl_worldbank
from .spiders.boe import crawl_boe

def classify_sector(text: str) -> str:
    t = text.lower()
    best = ("기타", 0)
    for sector, kws in SECTOR_KEYWORDS.items():
        score = sum(1 for k in kws if k in t)
        if score > best[1]:
            best = (sector, score)
    return best[0] if best[1] > 0 else "기타"

def upsert_report(sess: Session, row: Tuple):
    region, institution, title, pub_iso, pdf_url, page_url = row
    # 중복 체크: pdf_url 기준
    exists = sess.execute(select(Report).where(Report.pdf_url == pdf_url)).scalar_one_or_none()
    if exists:
        return exists
    # 요약 & 키워드
    summary, kws = summarize_and_keywords(title, pdf_url, lang="ko")
    r = Report(
        region=region,
        institution=institution,
        sector=classify_sector(f\"{title} {summary}\"),
        title=title,
        published_date=pub_iso,
        summary=summary[:500],
        keywords=\", \".join(kws[:5]),
        pdf_url=pdf_url,
        page_url=page_url or pdf_url,
        language=\"ko\" if any(ord(c)>127 for c in title) else \"en\"
    )
    sess.add(r)
    sess.commit()
    return r

def run_all():
    init_db()
    sess = SessionLocal()
    try:
        for crawler in [crawl_kiep, crawl_kiet, crawl_kdi, crawl_oecd, crawl_worldbank, crawl_boe]:
            try:
                for row in crawler():
                    upsert_report(sess, row)
            except Exception as e:
                print(\"[WARN] crawler error:\", crawler.__name__, e)
    finally:
        sess.close()

if __name__ == \"__main__\":
    run_all()
    print(\"[DONE] Ingestion complete.\")
