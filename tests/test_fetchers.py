"""Tests for picking the Apify actor and mapping its output. Run with:  python -m pytest tests

No network and no Apify credits: they use the built-in fake items.
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import fetchers
from links import parse_link

ALL_STARS = [1, 2, 3, 4, 5]
WITH_PID = "https://www.flipkart.com/kadai/p/itm5c7d84848d7b5?pid=PTPF829JDVJMPTKF"
WITHOUT_PID = "https://www.flipkart.com/kadai/p/itm5c7d84848d7b5"
MYNTRA = "https://www.myntra.com/cookware/brand/kadhai/28907678/buy"


@pytest.mark.parametrize("url, key", [
    ("https://www.amazon.in/dp/B0CJ4T8XK2", "amazon"), (WITH_PID, "flipkart"),
    (WITHOUT_PID, "flipkart_no_pid"), (MYNTRA, "myntra")])
def test_actor_for_each_link(url, key):
    assert fetchers.actor_key(parse_link(url)) == key


def test_flipkart_without_pid_input():
    link = parse_link(WITHOUT_PID)
    assert fetchers.flipkart_no_pid_input(link, 50, ALL_STARS) == {
        "start_urls": [{"url": WITHOUT_PID}], "max_reviews_per_product": 50, "sort_by": "MOST_RECENT"}
    assert fetchers.flipkart_no_pid_input(link, 50, [1, 2])["sort_by"] == "NEGATIVE_FIRST"


def test_myntra_input_filters_stars_only_when_asked():
    link = parse_link(MYNTRA)
    assert "ratings" not in fetchers.myntra_input(link, 50, ALL_STARS)
    assert fetchers.myntra_input(link, 50, [3, 1])["ratings"] == ["1", "3"]


@pytest.mark.parametrize("url, platform, product_id, first_date", [
    (WITHOUT_PID, "flipkart", "itm5c7d84848d7b5", "1 August 2026"),
    (MYNTRA, "myntra", "28907678", "9 August 2026")])
def test_fake_items_become_our_columns(url, platform, product_id, first_date):
    link = parse_link(url)
    df = fetchers.to_reviews(fetchers.fake_items(fetchers.actor_key(link)), link)
    assert list(df.columns) == fetchers.COLUMNS
    assert len(df) == 3  # the row without text is dropped
    assert set(df["platform"]) == {platform} and set(df["product_id"]) == {product_id}
    assert df["date"].iloc[0] == first_date
    assert df["rating"].tolist() == [1, 2, 5]
