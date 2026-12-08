"""personalsite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps import views as sitemaps_views
from django.urls import include, path
from rest_framework.authtoken import views as authtoken_views

from blog.sitemaps import BlogSitemap

sitemaps = {
    "blog": BlogSitemap
}

urlpatterns = [
    path("", include("public.urls")),
    path("dash/", include("dashboard.urls")),
    path("gman/", include("groceries.urls")),
    path("rman/", include("reminders.urls")),
    path("yesman/", include("yesman.urls")),
    path("search/", include("searches.urls")),
    path("ktc/", include("kateycareer.urls")),
    path("pixelart/", include("pixelart.urls")),
    path("recipe-journal/", include("recipe_journal.urls")),
    path("blog/", include("blog.urls")),
    path("ingman/", include("ingman.urls")),
    path("budget/", include("budget.urls")),
    path("pcal/", include("pcal.urls")),
    path("til/", include("til.urls")),
    path("pranav-tracker/", include("pranav_tracker.urls")),
    path("api-token-auth/", authtoken_views.obtain_auth_token),
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemaps_views.sitemap, {"sitemaps": sitemaps}, name="sitemap")
]
# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
