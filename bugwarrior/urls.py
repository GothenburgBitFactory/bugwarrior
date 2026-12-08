"""Cache HTTP results, and shorten the URLs that bugwarrior writes into tasks."""

import os
from typing import Any, Self

import dogpile.cache
import requests

from bugwarrior.config import schema

DOGPILE_CACHE_PATH = os.path.expanduser(
    "".join([os.getenv("XDG_CACHE_HOME", "~/.cache"), "/dagd-py3.dbm"])
)

if not os.path.isdir(os.path.dirname(DOGPILE_CACHE_PATH)):
    os.makedirs(os.path.dirname(DOGPILE_CACHE_PATH))
CACHE_REGION = dogpile.cache.make_region().configure(
    "dogpile.cache.dbm", arguments={"filename": DOGPILE_CACHE_PATH}
)


class URLShortener:
    _instance = None

    def __new__(cls, *args: Any, **kwargs: Any) -> Self:
        if not cls._instance:
            cls._instance = super().__new__(cls, *args, **kwargs)
        return cls._instance

    @CACHE_REGION.cache_on_arguments()
    def shorten(self, url: str) -> str:
        if not url:
            return ""
        base = "https://da.gd/s"
        return requests.get(base, params={"url": url}).text.strip()


def get_processed_url(main_config: schema.MainSectionConfig, url: str) -> str:
    """Returns a URL with conditional processing.

    If the following config key are set:

    - [general]shorten

    returns a shortened URL; otherwise returns the URL unaltered.

    """
    if main_config.shorten:
        return URLShortener().shorten(url)
    return url
