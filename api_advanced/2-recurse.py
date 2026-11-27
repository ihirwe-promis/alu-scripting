#!/usr/bin/python3
"""Recursively collect all hot post titles from a subreddit."""

import requests
from urllib.parse import urlencode


def recurse(subreddit, hot_list=None, after=None):
    """Return all hot post titles, or None when the subreddit is invalid."""
    if hot_list is None:
        hot_list = []
    params = {"limit": 100}
    if after:
        params["after"] = after
    url = "https://www.reddit.com/r/{}/hot.json?{}".format(
        subreddit, urlencode(params)
    )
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
        if response.status_code != 200:
            return None
        data = response.json().get("data", {})
    except (requests.RequestException, ValueError, TypeError):
        return None

    posts = data.get("children", [])
    hot_list.extend(post["data"]["title"] for post in posts)
    next_after = data.get("after")
    if next_after:
        return recurse(subreddit, hot_list, next_after)
    return hot_list

    return hot_list
