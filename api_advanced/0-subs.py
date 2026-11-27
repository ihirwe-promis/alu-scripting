#!/usr/bin/python3
"""Return the subscriber count for a subreddit."""

import json
import requests


def number_of_subscribers(subreddit):
    """Return the total subscriber count, or 0 for an invalid subreddit."""
    url = "https://www.reddit.com/r/{}/about.json".format(subreddit)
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
            return 0
        return int(response.json().get("data", {}).get("subscribers", 0))
    except (requests.RequestException, ValueError, TypeError, KeyError):
        return 0
