# Task: Frontend Implementation (Next.js)

## Context
Provide a mobile-friendly web interface for users to view collected news articles. Validated on Next.js 16.1.1.

## Specifications

### Tech Stack
- **Framework:** Next.js (App Router, TypeScript)
- **Styling:** CSS Modules or Tailwind (if configured) - *Stick to project standard*.
- **Data Source:** Read directly from `news_data.db` (SQLite) via API Route.

### Pages & Routing
1.  **Main Dashboard (`/`)**
    - **Header:** Title + Last Updated Time.
    - **Filter Bar:** Horizontal scroll or dropdown for Categories (Total, Politics, Economy, etc.).
    - **News List:** Grid or List of News Cards.

### UI Components
- **News Card:**
    - **Thumbnail:** Top or Left.
    - **Badge:** Category Name.
    - **Title:** Bold text.
    - **Expandable/Modal:** Click to view full `content`.
    - **Link:** "Read Original" button/link.

### API Integration (`/api/articles`)
- GET Endpoint.
- Query Params: `category` (optional), `limit` (default 50).
- Return: JSON array of articles.

### Mobile Optimization
- Responsive design.
- Touch-friendly tap targets (cards, buttons).
