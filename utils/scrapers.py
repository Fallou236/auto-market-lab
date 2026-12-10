"""Scrapers used inside the app (requests + BeautifulSoup, one page at a time)."""
import re
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

from utils.config import SOURCES

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"}


def to_number(text):
    if text is None:
        return None
    digits = re.sub(r"\D", "", text)
    return int(digits) if digits else None


def get_soup(url):
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def scrape_dakar_auto_page(page):
    soup = get_soup(SOURCES["dakar_auto"]["url"].format(page=page))
    rows = []
    for card in soup.find_all("div", class_="listings-cards__list-item"):
        try:
            link = card.find("h2", class_="listing-card__header__title").find("a")
            words = link.get("title", link.text).split()
            year = None
            if words and words[-1].isdigit():
                year = int(words[-1])
                words = words[:-1]
            category_block = card.find("h4", class_="listing-card__header__category")
            badge = category_block.find("small")
            condition = badge.text.strip() if badge else None
            category = category_block.text.replace(condition or "", "").strip()
            price = card.find("h3", class_="listing-card__header__price").text
            mileage = transmission = fuel = None
            for li in card.find_all("li", class_="listing-card__attribute"):
                text = li.text.strip()
                if li.find("i", class_="icon-road-perspective"):
                    mileage = to_number(text)
                elif li.find("i", class_="icon-gear-icon"):
                    transmission = text
                elif li.find("i", class_="icon-fuel"):
                    fuel = text
            owner = card.find("p", class_="time-author")
            image = card.find("img")
            rows.append({
                "brand": words[0].title() if words else None,
                "model": " ".join(words[1:]) or None,
                "year": year,
                "condition": condition,
                "price": to_number(price),
                "mileage": mileage,
                "transmission": transmission,
                "fuel": fuel,
                "owner": owner.text.replace("Par", "", 1).strip() if owner else None,
                "image_url": urljoin("https://dakar-auto.com", image.get("src")) if image else None,
                "category": category,
                "page": page,
            })
        except AttributeError:
            continue
    return rows


def scrape_gaaraas_page(page):
    soup = get_soup(SOURCES["gaaraas"]["url"].format(page=page))
    rows = []
    for card in soup.find_all("a", class_="common-ad-card"):
        try:
            words = card.find("h4").text.replace("\u2012", "-").split()
            year = int(words[0]) if words and words[0].isdigit() else None
            if year:
                words = words[1:]
            price = card.find("span", class_="price")
            mileage = card.select_one("div.ad-vehicle-mileage div.value")
            gearbox = card.select_one("div.transmission span")
            region = card.find("div", class_="location")
            rows.append({
                "brand": words[0].title() if words else None,
                "model": " ".join(words[1:]) or None,
                "year": year,
                "price": to_number(price.text) if price else None,
                "mileage": to_number(mileage.text) if mileage else None,
                "gearbox": gearbox.text.strip() if gearbox else None,
                "region": region.text.strip() if region else None,
                "page": page,
            })
        except AttributeError:
            continue
    return rows


SCRAPERS = {"dakar_auto": scrape_dakar_auto_page, "gaaraas": scrape_gaaraas_page}


def scrape_pages(source, first, last, on_page=None):
    """Scrape pages first..last; on_page(page, n_rows, error) is called after each page."""
    rows = []
    for page in range(first, last + 1):
        error = None
        try:
            page_rows = SCRAPERS[source](page)
        except requests.RequestException as exc:
            page_rows, error = [], str(exc)
        rows.extend(page_rows)
        if on_page:
            on_page(page, len(page_rows), error)
    return pd.DataFrame(rows)
