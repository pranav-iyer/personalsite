from django.contrib.syndication.views import Feed
from django.urls import reverse
from .models import BlogPost


class BlogPostFeed(Feed):
    title = "Pranav Iyer's Blog"
    link = "/"
    description = "Pranav's latest blog posts."

    def items(self):
        return BlogPost.objects.filter(
            published__isnull=False
        ).order_by("-published")[:20]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.text[:300]

    def item_link(self, item):
        return reverse("blog:post", args=[item.id])
