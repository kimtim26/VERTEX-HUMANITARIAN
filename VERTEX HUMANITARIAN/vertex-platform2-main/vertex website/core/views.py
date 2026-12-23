from django.conf import settings
from django.core.mail import send_mail
from smtplib import SMTPException
import logging
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EnquiryForm
from .models import (
    Article,
    Capability,
    CompanyInformation,
    ExpertisePortfolio,
    Location,
    PolicyDocument,
    Project,
    Publication,
    TeamMember,
)


def company_context():
    return {
        "company": CompanyInformation.objects.filter(pk=1).first(),
    }


def home(request):
    return render(request, "home.html", {
        **company_context(),
        "expertise_portfolios": ExpertisePortfolio.objects.filter(is_published=True),
        "projects": Project.objects.filter(is_published=True),
        "publications": Publication.objects.filter(is_published=True)[:3],
        "locations": Location.objects.filter(is_published=True),
        "team": TeamMember.objects.filter(is_published=True),
    })


def about(request):
    return render(request, "about.html", company_context())


def expertise(request):
    return render(request, "expertise.html", {
        **company_context(),
        "portfolios": ExpertisePortfolio.objects.filter(is_published=True),
    })


def capabilities(request):
    return render(request, "capabilities.html", {
        **company_context(),
        "capabilities": Capability.objects.filter(is_published=True),
    })


def research(request):
    publications = Publication.objects.filter(is_published=True)
    category = request.GET.get("category", "").strip()
    query = request.GET.get("q", "").strip()
    if category:
        publications = publications.filter(category=category)
    if query:
        publications = publications.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(author_or_institution__icontains=query))
    return render(request, "research.html", {
        **company_context(),
        "publications": publications,
        "categories": Publication.CATEGORY_CHOICES,
    })


def where_we_work(request):
    return render(request, "where-we-work.html", {
        **company_context(),
        "locations": Location.objects.filter(is_published=True),
    })


def people(request):
    return render(request, "people.html", {
        **company_context(),
        "team": TeamMember.objects.filter(is_published=True),
    })


def contact(request):
    form = EnquiryForm(request.POST or None)
    submitted = False
    if request.method == "POST" and form.is_valid():
        enquiry = form.save()
        recipient = getattr(settings, "VERTEX_CONTACT_EMAIL", "")
        if recipient:
            try:
                send_mail(
                    subject=f"[Vertex website] {enquiry.subject}",
                    message=(
                        f"From: {enquiry.full_name} <{enquiry.email}>\n"
                        f"Organisation: {enquiry.organisation}\n"
                        f"Telephone: {enquiry.telephone}\n"
                        f"Country: {enquiry.country}\n"
                        f"Category: {enquiry.get_category_display()}\n\n"
                        f"{enquiry.message}"
                    ),
                    from_email=getattr(settings, "DEFAULT_FROM_EMAIL", "webmaster@localhost"),
                    recipient_list=[recipient],
                )
            except SMTPException:
                logging.getLogger(__name__).exception("Unable to send enquiry notification")
        submitted = True
        form = EnquiryForm()
    return render(request, "contact.html", {**company_context(), "form": form, "submitted": submitted})


def project_list(request):
    projects = Project.objects.filter(is_published=True)
    country = request.GET.get("country", "").strip()
    sector = request.GET.get("sector", "").strip()
    project_type = request.GET.get("type", "").strip()
    year = request.GET.get("year", "").strip()
    if country:
        projects = projects.filter(country__iexact=country)
    if sector:
        projects = projects.filter(sector__iexact=sector)
    if project_type:
        projects = projects.filter(project_type__iexact=project_type)
    if year:
        projects = projects.filter(year=year)
    return render(request, "projects.html", {
        "projects": projects,
        "countries": Project.objects.filter(is_published=True).exclude(country="").values_list("country", flat=True).distinct(),
        "sectors": Project.objects.filter(is_published=True).exclude(sector="").values_list("sector", flat=True).distinct(),
        "types": Project.objects.filter(is_published=True).exclude(project_type="").values_list("project_type", flat=True).distinct(),
        "years": Project.objects.filter(is_published=True).exclude(year=None).values_list("year", flat=True).distinct(),
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    return render(request, "project_detail.html", {"project": project})


def publication_detail(request, slug):
    publication = get_object_or_404(Publication, slug=slug, is_published=True)
    return render(request, "publication_detail.html", {"publication": publication})


def person_detail(request, slug):
    person = get_object_or_404(TeamMember, slug=slug, is_published=True)
    return render(request, "person_detail.html", {"person": person})


def news(request):
    articles = Article.objects.filter(is_published=True)
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    if query:
        articles = articles.filter(Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(body__icontains=query))
    if category:
        articles = articles.filter(category__iexact=category)
    categories = Article.objects.filter(is_published=True).exclude(category="").values_list("category", flat=True).distinct()
    return render(request, "news.html", {"articles": articles, "categories": categories})


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_published=True)
    return render(request, "article_detail.html", {"article": article})


def policies(request):
    return render(request, "policies.html", {
        "policies": PolicyDocument.objects.filter(is_published=True),
    })


def placeholder(request, page_title):
    return render(request, "placeholder.html", {"page_title": page_title})