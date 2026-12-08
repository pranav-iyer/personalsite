from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = "yearly"

    def items(self):
        return [
            "index",
            "about",
            "request_account",
            "fav_chars",
        ]

    def location(self, item):
        return reverse(item)
