import os
from datetime import datetime, timedelta, timezone

APP_NAME = "report_harvester"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

# SQLite DB file
DB_PATH = os.path.join(ROOT_DIR, "reports.db")

# 2년 이내 필터 (오늘 기준)
TODAY = datetime.now(timezone.utc)
TWO_YEARS_AGO = TODAY - timedelta(days=365*2 + 1)

# User agent
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
}

# Regions
REGION_DOMESTIC = "국내"
REGION_GLOBAL   = "해외"

# 산업 분야 기본 분류(간단 예시, 필요시 확장)
SECTOR_KEYWORDS = {
    "반도체": ["semiconductor", "chip", "fab", "memory", "반도체", "칩"],
    "디스플레이": ["display", "oled", "lcd", "디스플레이"],
    "바이오/헬스": ["bio", "health", "pharma", "바이오", "제약", "헬스케어"],
    "자동차": ["auto", "car", "vehicle", "av", "ev", "자동차", "전기차"],
    "에너지": ["energy", "전력", "재생에너지", "석유", "가스", "수소"],
    "무역/통상": ["trade", "통상", "수출", "관세"],
    "금융/거시": ["금융", "통화", "인플레이션", "물가", "경기", "성장", "gdp", "거시"],
    "기술/디지털": ["ai", "digital", "ict", "데이터", "인공지능", "디지털"],
    "조선/해운": ["ship", "조선", "해운", "물류"],
    "기타": []
}
