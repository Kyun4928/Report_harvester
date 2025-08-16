# 산업/경제/정책 보고서 수집기 (Python)

## 구성
- `app/spiders/`: 기관별 크롤러 (KIEP, KIET, KDI, OECD, World Bank, Bank of England)
- `app/utils/`: PDF 텍스트 추출/요약/키워드
- `app/models.py`: SQLAlchemy 모델
- `app/db.py`: DB 초기화
- `app/ingest.py`: 전체 수집 파이프라인
- `app/webapp/app.py`: Flask UI (필터/검색/카드 뷰)

## 사용법
1) 의존성 설치
```
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) (선택) OpenAI 요약 활성화
```
export OPENAI_API_KEY=sk-...
```

3) 수집 실행
```
python -m app.ingest
```

4) 웹 UI 실행
```
python -m app.webapp.app
# 또는
FLASK_APP=app/webapp/app.py flask run
```

브라우저에서 `http://127.0.0.1:5000` 접속.

## 주의
- 2년 이내 자료만 DB에 저장합니다 (수정하려면 `app/config.py` 변경).
- 일부 사이트 구조 변경 시 선택자 조정이 필요할 수 있습니다.
- 동적 렌더링 페이지는 `selenium`을 연결해 보완 가능합니다.
