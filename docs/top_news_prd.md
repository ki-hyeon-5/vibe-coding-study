# PRD: Naver News Auto-Aggregator & Viewer (Mobile-First)

## 1. 프로젝트 개요
**목표:** 네이버 뉴스의 주요 섹션별 랭킹 뉴스(1~2위)를 4시간 간격으로 자동 수집하여 로컬 DB에 저장하고, 이를 모바일에서 확인 가능한 카드형 UI로 제공한다. 추후 생성형 AI가 이 데이터를 읽어 요약할 수 있도록 본문 데이터를 확보하는 것을 전제로 한다.

## 2. 기술 스택 (Tech Stack)
* **Language:** Python 3.9+
* **Scraping:** `requests`, `BeautifulSoup4` (필요시 `playwright` 사용 가능)
* **Database:** `SQLite` (파일형 DB, 확장성 고려)
* **Web Framework:** `Streamlit` (모바일 반응형 및 카드 UI 구현)
* **Scheduling:** `schedule` 라이브러리

## 3. 상세 기능 명세 (Specifications)

### A. 데이터 수집 (Scraper)
1.  **대상 URL:** 네이버 뉴스 랭킹 페이지 (섹션별)
    * 정치, 경제, 사회, 생활/문화, 세계, IT/과학 (총 6개 섹션)
2.  **수집 로직:**
    * 6개 섹션을 순회하며 각 섹션의 **랭킹 1위, 2위** 기사를 수집.
    * 각 기사의 링크로 들어가 **본문 전체(Full Text)**를 스크래핑.
3.  **수집 데이터 항목:**
    * `title` (기사 제목)
    * `category` (섹션명 - 예: 정치, 경제)
    * `content` (기사 본문 - HTML 태그 제거된 순수 텍스트)
    * `original_link` (기사 원문 URL)
    * `image_url` (기사 썸네일 이미지 URL)
    * `published_at` (수집 일시 - YYYY-MM-DD HH:MM:SS)

### B. 데이터 저장 (Database)
1.  **DB 파일:** `news_data.db` (SQLite3)
2.  **Table Schema (`articles`):**
    * `id` (Primary Key, Auto Increment)
    * `original_link` (Unique Key - 중복 수집 방지)
    * `category` (Text)
    * `title` (Text)
    * `content` (Text - AI 요약용)
    * `image_url` (Text)
    * `created_at` (Datetime)

### C. 스케줄링 (Automation)
1.  **주기:** 매 4시간마다 수집 로직 실행.
2.  **방식:** Python 스크립트가 실행되는 동안 `schedule` 라이브러리를 통해 백그라운드 작업 수행.
3.  **에러 처리:** 특정 섹션 수집 실패 시 전체 프로세스가 중단되지 않고 에러 로그(`scraping_error.log`)만 기록 후 다음 섹션 진행.

### D. 뷰어 (Web UI - Streamlit)
1.  **레이아웃:** 모바일 친화적인 **카드형 UI** 구성.
2.  **화면 구성:**
    * **Header:** "인기 뉴스 모음 (최근 업데이트 시간 표시)"
    * **Filter:** 카테고리별 필터링 기능 (전체 보기 / 정치 / 경제 등 선택 가능)
    * **News Card:**
        * 이미지 (상단 배치)
        * 제목 포맷: **[카테고리] 기사 제목** (Bold 처리)
        * **Expandable Area:** 카드 클릭 또는 '본문 보기' 버튼 클릭 시, 수집된 본문 텍스트가 아래로 펼쳐짐 (`st.expander` 활용).
        * '원문 보러가기' 링크 제공.

## 4. 제약 사항 및 개발 가이드
* **User-Agent:** `requests` 헤더에 일반 브라우저(Chrome/Mozilla) User-Agent값을 반드시 포함하여 봇 차단을 방지할 것.
* **파일 구조 분리:** 유지보수를 위해 기능을 모듈화할 것.
    * `main.py`: Streamlit 실행 및 UI 로직
    * `scraper.py`: 크롤링 및 데이터
