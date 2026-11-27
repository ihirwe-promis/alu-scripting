#!/usr/bin/python3
"""Print the titles of a subreddit's ten hottest posts."""

import requests


def top_ten(subreddit):
    """Print up to ten hot post titles, or None for an invalid subreddit."""
    url = "https://www.reddit.com/r/{}/hot.json?limit=10".format(subreddit)
    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": (
                    "alu-scripting:reddit-api:v1.0 "
                    "(by /u/alu-scripting)"
                )
            },
            allow_redirects=False,
            timeout=10,
        )
        if response.status_code in (301, 302, 303, 307, 308, 404):
            print(None)
            return
        if response.status_code != 200:
            return
        posts = response.json().get("data", {}).get("children", [])
        for post in posts[:10]:
            print(post["data"]["title"])
    except requests.RequestException:
        return
    except (ValueError, TypeError, KeyError):
        print(None)
