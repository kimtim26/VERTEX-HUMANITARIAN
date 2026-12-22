from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse
from django.urls import include, path

from core.models import Article, Project, Publication, TeamMember


def robots_txt(request):
    return HttpResponse(
        "User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /media/\n",
        content_type="text/plain",
    )

def sitemap_xml(request):
    urls = [
        "", "about/", "expertise/", "capabilities/", "projects/", "research/",
        "people/", "where-we-work/", "news/", "policies/", "contact/",
    ]
    for model, prefix in (
        (Project, "projects"),
        (Publication, "publications"),
        (TeamMember, "people"),
        (Article, "news"),
    ):
        urls.extend(
            f"{prefix}/{obj.slug}/"
            for obj in model.objects.filter(is_published=True)
        )
    origin = f"{'https' if request.is_secure() else 'http'}://{request.get_host()}"
    entries = "\n".join(
        f"<url><loc>{origin}/{url}</loc></url>" for url in urls
    )
    return HttpResponse(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{entries}</urlset>',
        content_type="application/xml",
    )

urlpatterns = [
    path("admin/", admin.site.urls),
    path("robots.txt", robots_txt, name="robots"),
    path("sitemap.xml", sitemap_xml, name="sitemap"),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
