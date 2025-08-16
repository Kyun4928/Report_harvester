from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Date, Text

class Base(DeclarativeBase):
    pass

class Report(Base):
    __tablename__ = "reports"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region: Mapped[str] = mapped_column(String(10))              # 국내 / 해외
    institution: Mapped[str] = mapped_column(String(100))        # 발행기관
    sector: Mapped[str] = mapped_column(String(50))              # 산업 분야
    title: Mapped[str] = mapped_column(String(500))
    published_date: Mapped[str] = mapped_column(String(20))      # YYYY-MM-DD
    summary: Mapped[str] = mapped_column(Text)                   # 500자 내외 요약
    keywords: Mapped[str] = mapped_column(String(300))           # 쉼표 구분 키워드
    pdf_url: Mapped[str] = mapped_column(String(1000))           # PDF 원문 링크
    page_url: Mapped[str] = mapped_column(String(1000))          # 상세 페이지(있으면)
    language: Mapped[str] = mapped_column(String(10), default="ko")  # 언어 코드
