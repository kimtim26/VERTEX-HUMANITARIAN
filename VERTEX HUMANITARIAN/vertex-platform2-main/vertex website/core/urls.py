from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),

    path("about/", views.about, name="about"),

    path(
        "expertise/",
        views.expertise,
        name="expertise",
    ),

    path(
        "capabilities/",
        views.capabilities,
        name="capabilities",
    ),

    path(
        "research/",
         views.research,
         name="research",
    ),

    path(
        "where-we-work/",
         views.where_we_work,
         name="where-we-work",
    ),

    path(
        "people/",
         views.people,
         name="people",
    ),

    path(
        "contact/",
         views.contact,
         name="contact",
    ),
    path("projects/", views.project_list, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project-detail"),
    path("publications/<slug:slug>/", views.publication_detail, name="publication-detail"),
    path("people/<slug:slug>/", views.person_detail, name="person-detail"),
    path("news/", views.news, name="news"),
    path("news/<slug:slug>/", views.article_detail, name="article-detail"),
    path("policies/", views.policies, name="policies"),
]