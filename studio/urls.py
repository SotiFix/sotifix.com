from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from django.http import HttpResponse
from portal import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("account/", views.account, name="account"), path("account/index.html", views.account),
    path("account/logout/", views.signout, name="signout"),
    path("community/", views.community, name="community"), path("community/index.html",views.community),
    path("support/", views.support, name="support"), path("support/index.html",views.support),
    path("news/", views.news_index, name="news"), path("news/index.html", views.news_index),
    path("news/entry/<int:pk>/", views.news_detail, name="news_detail"),
    path("robots.txt", lambda request: HttpResponse("User-agent: *\\nDisallow: /admin/\\nDisallow: /account/\\nDisallow: /support/\\nSitemap: https://sotifix.com/sitemap.xml\\n".replace("\\n","\n"),content_type="text/plain")),
    path("sitemap.xml", lambda request: HttpResponse((__import__("django.conf",fromlist=["settings"]).settings.BASE_DIR / "sitemap.xml").read_bytes(),content_type="application/xml")),
    path("googleb3f4ca26fed55a2a.html", views.static_page, {"page":"googleb3f4ca26fed55a2a.html"}),
]
for directory in ("", "project/", "project/cloudnas/", "project/website/", "games/", "faq/", "downloads/", "news/project-catalog/", "news/website-preview/"):
    filename = directory + "index.html"
    urlpatterns += [path(directory, views.static_page, {"page":filename}), path(filename, views.static_page, {"page":filename})]
