from django.contrib import admin

from .models import (
    Article,
    Capability,
    CompanyInformation,
    Enquiry,
    ExpertisePortfolio,
    Location,
    PolicyDocument,
    Project,
    Publication,
    TeamMember,
)


@admin.register(CompanyInformation)
class CompanyInformationAdmin(admin.ModelAdmin):
    list_display = ("public_name", "registered_name", "general_email", "phone")


class PublishedAdmin(admin.ModelAdmin):
    list_filter = ("is_published",)
    search_fields = ("title",)


@admin.register(ExpertisePortfolio)
class ExpertisePortfolioAdmin(PublishedAdmin):
    list_display = ("title", "order", "is_published")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Capability)
class CapabilityAdmin(PublishedAdmin):
    list_display = ("title", "order", "is_published")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Project)
class ProjectAdmin(PublishedAdmin):
    list_display = ("title", "country", "sector", "year", "is_published")
    list_filter = ("is_published", "country", "sector", "project_type", "year")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Publication)
class PublicationAdmin(PublishedAdmin):
    list_display = ("title", "category", "publication_date", "is_published")
    list_filter = ("is_published", "category", "publication_date")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(TeamMember)
class TeamMemberAdmin(PublishedAdmin):
    list_display = ("full_name", "position", "role_category", "order", "is_published")
    list_filter = ("is_published", "role_category")
    search_fields = ("full_name", "position")
    prepopulated_fields = {"slug": ("full_name",)}


@admin.register(Location)
class LocationAdmin(PublishedAdmin):
    list_display = ("country", "region", "city", "presence_type", "is_published")
    list_filter = ("is_published", "presence_type", "country")


@admin.register(Article)
class ArticleAdmin(PublishedAdmin):
    list_display = ("title", "category", "publish_at", "is_published")
    list_filter = ("is_published", "category")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(PolicyDocument)
class PolicyDocumentAdmin(PublishedAdmin):
    list_display = ("title", "publication_date", "version", "is_published")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "organisation", "category", "status", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("full_name", "organisation", "email", "subject", "message")
    readonly_fields = ("full_name", "organisation", "email", "telephone", "country", "category", "subject", "message", "created_at")
