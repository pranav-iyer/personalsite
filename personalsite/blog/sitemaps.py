from django.contrib.sitemaps import Sitemap
from .models import BlogPost


class BlogSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return BlogPost.objects.filter(
            published__isnull=False
        )

    def lastmod(self, obj):
        return obj.updated
