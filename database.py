import sqlite3
import datetime
from typing import List, Optional, Dict, Any

DB_PATH = 'news_data.db'

def init_db():
    """데이터베이스를 초기화하고 articles 테이블이 없으면 생성합니다."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 기사 저장용 테이블 생성
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_link TEXT UNIQUE,  -- 중복 방지를 위한 유니크 키
            category TEXT,              -- 뉴스 카테고리 (정치, 경제 등)
            title TEXT,                 -- 기사 제목
            content TEXT,               -- 기사 본문
            image_url TEXT,             -- 썸네일 이미지 URL
            created_at DATETIME         -- 수집 일시
        )
    ''')
    
    conn.commit()
    conn.close()

def save_article(article: Dict[str, Any]) -> bool:
    """
    개별 기사를 데이터베이스에 저장합니다.
    
    Args:
        article (dict): 기사 정보를 담은 딕셔너리
    
    Returns:
        bool: 저장 성공 시 True, 중복 등으로 실패 시 False
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO articles (original_link, category, title, content, image_url, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            article.get('original_link'),
            article.get('category'),
            article.get('title'),
            article.get('content'),
            article.get('image_url'),
            datetime.datetime.now()
        ))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # 이미 존재하는 기사 (중복)
        return False
    except Exception as e:
        print(f"기사 저장 중 오류 발생: {e}")
        return False
    finally:
        conn.close()

def get_articles(category: str = "Total", limit: int = 50) -> List[Dict[str, Any]]:
    """
    저장된 기사 목록을 조회합니다.
    
    Args:
        category (str): 필터링할 카테고리 (기본값: "Total")
        limit (int): 조회할 기사 수 (기본값: 50)
        
    Returns:
        list: 기사 정보 딕셔너리 리스트
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # 컬럼명으로 접근 가능하게 설정
    cursor = conn.cursor()
    
    query = "SELECT * FROM articles"
    params = []
    
    if category != "Total":
        query += " WHERE category = ?"
        params.append(category)
        
    query += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]
