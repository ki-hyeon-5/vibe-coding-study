# Task: Scraper Implementation

## Context
Develop a Python-based web scraper to collect news articles from Naver News Ranking pages. This component is responsible for fetching raw data that will be stored in the database.

## Specifications

### Target URLs
- **Base URL:** Naver News Ranking Page
- **Sections:**
    - Politics (100)
    - Economy (101)
    - Society (102)
    - Culture (103)
    - World (104)
    - IT/Science (105)

### Logic
1.  **Iterate** through all 6 sections.
2.  **Select** top 2 articles (Rank 1 & 2) from each section.
3.  **Visit** each article's detail link.
4.  **Extract** full content (remove HTML tags, scripts, styles).

### Data Points to Collect
- `title`: Article Title
- `category`: Section Name (e.g., Politics, Economy)
- `content`: Full Cleaned Text
- `original_link`: Source URL (Unique Identifier)
- `image_url`: Thumbnail/Main Image URL
- `published_at`: Collection Timestamp (YYYY-MM-DD HH:MM:SS)

### Constraints
- **User-Agent:** Must use a standard browser User-Agent (Chrome/Mozilla) to avoid blocking.
- **Error Handling:** If a section fails, log error to `scraping_error.log` and continue to the next section. Do not crash the entire process.
- **Library:** `requests` + `BeautifulSoup4` (preferred).

## Output
- Call `database.save_article()` for each successfully scraped article.
