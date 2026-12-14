"""2026-12 Michelin markup: booking placeholder link precedes the restaurant link."""

import unittest

from bs4 import BeautifulSoup

from michelin_scraper.scraping.listing_page import _extract_restaurant_url


class ListingCardLinkTests(unittest.TestCase):
    def test_skips_booking_placeholder_link(self) -> None:
        card = BeautifulSoup(
            '<div class="card__menu">'
            '<a href="/en/tw/null/null/restaurants?id=le-palais" class="info-box">可供訂位</a>'
            '<a href="/tw/zh_TW/taipei-region/taipei/restaurant/le-palais" class="image-wrapper"></a>'
            '<a href="/tw/zh_TW/hotels-stays/taipei/palais-de-chine-7560">Hotel</a>'
            "</div>",
            "html.parser",
        ).div

        self.assertEqual(
            _extract_restaurant_url(card),
            "https://guide.michelin.com/tw/zh_TW/taipei-region/taipei/restaurant/le-palais",
        )


if __name__ == "__main__":
    unittest.main()
