from django.db import models
from django.urls import reverse
from django.core.validators import FileExtensionValidator


class PublishedModel(models.Model):
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CompanyInformation(models.Model):
    public_name = models.CharField(max_length=240, default="Vertex Humanitarian & Development Consultancy")
    registered_name = models.CharField(max_length=240, blank=True)
    slogan = models.CharField(max_length=240, blank=True)
    overview = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    purpose = models.TextField(blank=True)
    registered_office = models.TextField(blank=True)
    postal_address = models.TextField(blank=True)
    general_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)

    class Meta:
        verbose_name = "Company information"
        verbose_name_plural = "Company information"

    def __str__(self):
        return self.public_name


class ExpertisePortfolio(PublishedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    services = models.TextField(blank=True, help_text="One service per line.")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order", "title")

    def __str__(self):
        return self.title


class Capability(PublishedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    deliverables = models.TextField(blank=True, help_text="One deliverable per line.")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order", "title")

    def __str__(self):
        return self.title


class Project(PublishedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    country = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=180, blank=True)
    commissioning_organisation = models.CharField(max_length=180, blank=True)
    period = models.CharField(max_length=120, blank=True)
    sector = models.CharField(max_length=120, blank=True)
    project_type = models.CharField(max_length=120, blank=True)
    year = models.PositiveIntegerField(null=True, blank=True)
    assignment_description = models.TextField()
    vertex_role = models.TextField(blank=True)
    methodology = models.TextField(blank=True)
    results = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="projects/", blank=True)

    class Meta:
        ordering = ("-year", "-created_at")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project-detail", args=[self.slug])


class Publication(PublishedModel):
    CATEGORY_CHOICES = (
        ("research-report", "Research report"),
        ("baseline", "Baseline study"),
        ("endline", "Endline study"),
        ("evaluation", "Evaluation report"),
        ("policy-brief", "Policy brief"),
        ("technical-paper", "Technical paper"),
        ("working-paper", "Working paper"),
        ("article", "Research article"),
        ("learning-report", "Learning report"),
        ("other", "Other knowledge product"),
    )
    title = models.CharField(max_length=240)
    slug = models.SlugField(unique=True)
    author_or_institution = models.CharField(max_length=240, blank=True)
    publication_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="other")
    cover_image = models.ImageField(upload_to="publications/", blank=True)
    pdf_file = models.FileField(
        upload_to="publications/pdfs/",
        blank=True,
        validators=[FileExtensionValidator(["pdf"])],
    )
    download_link = models.URLField(blank=True)

    class Meta:
        ordering = ("-publication_date", "-created_at")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("publication-detail", args=[self.slug])


class TeamMember(PublishedModel):
    ROLE_CHOICES = (
        ("director", "Director"),
        ("management", "Senior management"),
        ("specialist", "Technical specialist"),
        ("associate", "Research associate"),
        ("consultant", "Associate consultant"),
    )
    full_name = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    position = models.CharField(max_length=180)
    role_category = models.CharField(max_length=20, choices=ROLE_CHOICES)
    photograph = models.ImageField(upload_to="people/", blank=True)
    biography = models.TextField(blank=True)
    education = models.TextField(blank=True)
    experience = models.TextField(blank=True)
    areas_of_expertise = models.TextField(blank=True)
    memberships = models.TextField(blank=True)
    public_email = models.EmailField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order", "full_name")

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse("person-detail", args=[self.slug])


class Location(PublishedModel):
    country = models.CharField(max_length=120)
    region = models.CharField(max_length=120, blank=True)
    city = models.CharField(max_length=120, blank=True)
    description = models.TextField(blank=True)
    presence_type = models.CharField(
        max_length=30,
        choices=(("office", "Verified office"), ("project", "Verified project location"), ("other", "Other verified presence")),
        default="other",
    )

    class Meta:
        ordering = ("country", "region", "city")

    def __str__(self):
        return ", ".join(value for value in (self.city, self.region, self.country) if value)


class Article(PublishedModel):
    title = models.CharField(max_length=240)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=120, blank=True)
    excerpt = models.TextField(blank=True)
    body = models.TextField()
    cover_image = models.ImageField(upload_to="news/", blank=True)
    publish_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-publish_at", "-created_at")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("article-detail", args=[self.slug])


class PolicyDocument(PublishedModel):
    title = models.CharField(max_length=240)
    slug = models.SlugField(unique=True)
    pdf_file = models.FileField(
        upload_to="policies/",
        validators=[FileExtensionValidator(["pdf"])],
    )
    publication_date = models.DateField(null=True, blank=True)
    version = models.CharField(max_length=30, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class Enquiry(models.Model):
    CATEGORY_CHOICES = (
        ("general", "General enquiry"),
        ("consultancy", "Consultancy services"),
        ("research", "Research partnership"),
        ("technical", "Technical assistance"),
        ("collaboration", "Project collaboration"),
        ("procurement", "Procurement and tender enquiries"),
        ("media", "Media enquiries"),
        ("careers", "Careers"),
        ("other", "Other"),
    )
    STATUS_CHOICES = (("new", "New"), ("in_progress", "In progress"), ("closed", "Closed"))
    full_name = models.CharField(max_length=180)
    organisation = models.CharField(max_length=180, blank=True)
    email = models.EmailField()
    telephone = models.CharField(max_length=40, blank=True)
    country = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    subject = models.CharField(max_length=240)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)
    admin_notes = models.TextField(blank=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.full_name}: {self.subject}"
