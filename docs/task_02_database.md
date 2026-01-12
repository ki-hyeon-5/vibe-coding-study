# Task: Database Implementation

## Context
Set up a local SQLite database to store scraped news articles. This serves as the data source for the frontend viewer and AI summarization.

## Specifications

### Database System
- **Type:** SQLite3
- **File Name:** `news_data.db`

### Schema: `articles` Table
| Column Name    | Type     | Constraints                  | Description                 |
| :---           | :---     | :---                         | :---                        |
| `id`           | INTEGER  | PK, Auto Increment           | Internal ID                 |
| `original_link`| TEXT     | UNIQUE                       | Prevent duplicate scraping  |
| `category`     | TEXT     | -                            | News Section                |
| `title`        | TEXT     | -                            | Article Title               |
| `content`      | TEXT     | -                            | Full Article Body           |
| `image_url`    | TEXT     | -                            | Image URL                   |
| `created_at`   | DATETIME | -                            | Collection Timestamp        |

### Required Operations
1.  **Init:** Create table if not exists.
2.  **Save:** Insert new article. Ignore if `original_link` already exists (UPSERT or IGNORE).
3.  **Fetch:** Retrieve articles sorted by `created_at` DESC. Support filtering by `category`.

## Integration
- Used by `scraper.py` to store data.
- Used by Frontend (Next.js API) to read data.
