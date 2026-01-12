import requests
from bs4 import BeautifulSoup
import time
import random
from database import save_article, init_db

# 네이버 뉴스 랭킹 섹션별 ID 매핑
SECTIONS = {
    "politics": "100",  # 정치
    "economy": "101",   # 경제
    "society": "102",   # 사회
    "culture": "103",   # 생활/문화
    "world": "104",     # 세계
    "it": "105"         # IT/과학
}

# 봇 차단 방지를 위한 User-Agent 헤더
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_soup(url):
    """URL 요청 후 BeautifulSoup 객체를 반환합니다."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"요청 실패 ({url}): {e}")
        return None

def get_article_detail(url):
    """
    기사 상세 페이지에서 본문과 이미지를 추출합니다.
    """
    soup = get_soup(url)
    if not soup:
        return None, None

    # 본문 추출 (네이버 뉴스 구조에 따라 다를 수 있음, 일반적인 구조 타겟팅)
    # 보통 id="dic_area" 또는 id="articleBodyContents"
    content_div = soup.select_one("#dic_area") or soup.select_one("#articleBodyContents")
    content = ""
    if content_div:
        # 불필요한 태그 제거
        for tag in content_div(['script', 'style', 'iframe', 'br']):
            tag.decompose()
        content = content_div.get_text(separator="\n", strip=True)

    # 이미지 추출 (og:image 메타 태그 활용이 가장 안정적)
    image_url = ""
    og_image = soup.select_one("meta[property='og:image']")
    if og_image:
        image_url = og_image['content']

    return content, image_url

def scrape_ranking_news():
    """
    각 섹션별 랭킹 1~2위 뉴스를 수집하여 DB에 저장합니다.
    """
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 뉴스 수집 시작...")
    init_db()  # DB 초기화 확인
    
    base_url = "https://news.naver.com/main/ranking/popularDay.naver"
    
    soup = get_soup(base_url)
    if not soup:
        print("랭킹 페이지 접속 실패")
        return

    # 랭킹 박스들을 찾습니다.
    ranking_boxes = soup.select(".rankingnews_box")
    
    for box in ranking_boxes:
        # 섹션 이름 확인 (예: 정치, 경제)
        header = box.select_one(".rankingnews_name")
        if not header:
            continue
            
        section_name = header.get_text(strip=True)
        print(f"[{section_name}] 수집 중...")
        
        # 1~5위 리스트 중 상위 2개만 타겟
        news_list = box.select("li")[:2]
        
        for idx, item in enumerate(news_list, 1):
            link_tag = item.select_one("a")
            if not link_tag:
                continue
                
            detail_url = link_tag['href']
            title = link_tag.get_text(strip=True)
            
            # 본문 및 이미지 상세 수집
            # 너무 빠른 요청 방지
            time.sleep(random.uniform(0.5, 1.5))
            content, image_url = get_article_detail(detail_url)
            
            if content:
                article_data = {
                    "original_link": detail_url,
                    "category": section_name,
                    "title": title,
                    "content": content,
                    "image_url": image_url
                }
                
                if save_article(article_data):
                    print(f"  - 저장 완료: {title[:20]}...")
                else:
                    print(f"  - 중복 건너뜀: {title[:20]}...")
            else:
                print(f"  - 본문 수집 실패: {detail_url}")

    print("수집 완료.")

if __name__ == "__main__":
    scrape_ranking_news()
