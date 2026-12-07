# API Integration Summary

## 1. GitHub API

**Endpoint:** https://api.github.com/users/redaintsober-bot

| Field | Retrieved Value |
|---|---|
| Username | redaintsober-bot |
| Public repositories | 2 |
| Followers | 0 |
| Following | 0 |
| Account created | 2026-05-11T12:31:50Z |

## 2. JSONPlaceholder API

**Endpoint:** https://jsonplaceholder.typicode.com/posts?_limit=5

Five sample posts were retrieved and stored in `posts.json`.

| Post ID | User ID | Title |
|---|---|---|
| 1 | 1 | sunt aut facere repellat provident occaecati excepturi optio reprehenderit |
| 2 | 1 | qui est esse |
| 3 | 1 | ea molestias quasi exercitationem repellat qui ipsa sit aut |
| 4 | 1 | eum et est occaecati |
| 5 | 1 | nesciunt quas odio |

## 3. Tools Used

- curl: Retrieves JSON data from HTTP API endpoints.
- jq: Parses and extracts selected JSON fields.
- Markdown: Documents the API responses.

## 4. Output Files

- `github_profile.json`: GitHub profile response.
- `posts.json`: Five JSONPlaceholder posts.
- `api_summary.md`: Summary of retrieved API data.

## 5. Conclusion

The GitHub REST API and JSONPlaceholder API were accessed successfully using curl. The returned JSON data was saved locally and processed using jq.
