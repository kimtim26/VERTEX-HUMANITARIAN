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
]