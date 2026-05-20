import re
import requests
from bs4 import BeautifulSoup


def parse_news(keywords, url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    tags = soup.find_all(["h1", "h2", "h3", "a", "span"])

    results = []

    for tag in tags:

        text = tag.get_text(strip=True)

        if len(text) < 15:
            continue

        words_in_text = re.findall(r'\b\w+\b', text.lower())

        for keyword in keywords:

            keyword = keyword.lower().strip()

            if keyword in words_in_text:

                if text not in results:
                    results.append(text)

                break

    return results