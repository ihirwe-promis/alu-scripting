# Reddit API

This project practices querying the Reddit API, parsing JSON responses, handling
pagination recursively, and sorting keyword counts.

## Files

- `0-subs.py`: returns the total subscriber count for a subreddit.
- `1-top_ten.py`: prints the titles of up to ten hot posts.
- `2-recurse.py`: recursively returns the titles of all hot posts.
- `3-count.py`: prints the sorted occurrence counts for requested keywords.

Each query uses the Requests library with a custom User-Agent and does not follow
redirects, so invalid subreddit names are not mistaken for search results.
