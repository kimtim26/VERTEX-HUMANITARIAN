from django.db import migrations


def seed_company(apps, schema_editor):
    CompanyInformation = apps.get_model("core", "CompanyInformation")
    ExpertisePortfolio = apps.get_model("core", "ExpertisePortfolio")
    Capability = apps.get_model("core", "Capability")
    TeamMember = apps.get_model("core", "TeamMember")
    Location = apps.get_model("core", "Location")

    CompanyInformation.objects.get_or_create(
        pk=1,
        defaults={
            "public_name": "Vertex Humanitarian & Development Consultancy",
            "registered_name": "VERTEX HUMANITARIAN AND DEVELOPMENT CONSULTANTS UGANDA LTD",
            "slogan": "Transforming Lives through Research, Co-Creation and Communitarism.",
            "overview": (
                "Vertex is an African-led, globally oriented humanitarian and development "
                "consultancy providing strategic advisory, research and evidence, technical "
                "assistance, programme design and implementation, monitoring and evaluation, "
                "and organizational transformation services."
            ),
            "vision": "To become a globally trusted African consultancy and knowledge platform advancing equitable, resilient and locally led humanitarian and development transformation.",
            "mission": "To generate evidence, strengthen systems, co-create solutions, and support communities and institutions to address complex humanitarian and development challenges and achieve sustainable social transformation.",
            "purpose": "We exist to bridge the gap between knowledge, policy, programming and lived realities.",
            "registered_office": "Uganda, Central Division, Kampala Central, Bukesa, 171234 Kampala GPO, Plot 160 Sir Apollo Kaggwa Road",
            "postal_address": "171234 Kampala GPO",
            "general_email": "",
            "phone": "",
        },
    )

    portfolios = [
        ("Humanitarian Action & HDP Nexus", "Supporting humanitarian response, early recovery, resilience and integrated approaches across the humanitarian-development-peace continuum.", "Humanitarian response\nEarly recovery\nResilience\nHDP Nexus programming\nConflict sensitivity\nDisaster risk reduction\nEmergency preparedness and response"),
        ("Human Wellbeing, MHPSS & Protection", "Supporting mental health, psychosocial wellbeing, protection, safeguarding and community-based approaches.", "Mental health and psychosocial support\nCommunity-based psychosocial support\nSuicide prevention\nProtection\nGender-based violence\nChild protection\nSafeguarding\nSocial wellbeing"),
        ("Peace, Social Cohesion & Transformation", "Working across peacebuilding, reconciliation, dialogue and conflict transformation.", "Peacebuilding\nReconciliation\nSocial cohesion\nDialogue\nConflict transformation\nCommunity mediation\nSocial transformation"),
        ("Livelihoods, Resilience & Climate", "Supporting livelihoods, economic empowerment, climate adaptation and environmental resilience.", "Livelihoods\nEconomic empowerment\nSelf-reliance\nClimate adaptation\nCommunity resilience\nDisaster risk reduction\nEnvironmental resilience"),
        ("Research, Evidence & Learning", "Generating credible evidence and supporting learning, accountability and adaptation across the programme cycle.", "Research\nNeeds assessments\nBaselines and endlines\nEvaluations\nOperational research\nPolicy research\nCitizen science\nCommunity-generated evidence\nPlanning, Monitoring, Evaluation and Learning\nOrganisational learning"),
        ("Advisory, Institutional Strengthening & Assurance", "Providing strategic advisory, programme design, capacity strengthening, monitoring and independent assurance.", "Strategic advisory\nOrganisational transformation\nCapacity strengthening\nLocalization\nProgramme design\nThird-party monitoring\nIndependent verification\nTechnical assistance\nConsortium support\nRapid technical deployment"),
    ]
    for order, (title, summary, services) in enumerate(portfolios, 1):
        ExpertisePortfolio.objects.update_or_create(
            slug=title.lower().replace("&", "and").replace(" ", "-").replace(",", "").replace("/", "-"),
            defaults={"title": title, "summary": summary, "services": services, "order": order, "is_published": True},
        )

    capabilities = [
        ("Localization", "Local systems mapping, co-design, sub-granting and prime-to-local transition support.", "Local systems and partner mapping\nCo-design with local actors\nSub-granting support\nPrime-to-local transition pathways"),
        ("Humanitarian-Development-Peace Nexus", "Integrated relief, recovery and peace programming with conflict analysis and Do No Harm.", "Conflict-sensitive programme design\nIntegrated nexus frameworks\nConsortium arrangements"),
        ("Lived Experience Engagement", "Advisory structures, co-facilitation and safe feedback governance with affected populations.", "Beneficiary advisory boards\nSurvivor co-facilitation\nSafe feedback mechanisms"),
        ("Research and Community Engagement", "Rigorous mixed-methods research combined with community entry, social mobilization and digital data collection.", "Needs assessments\nBaseline, midline and endline studies\nDigital data collection\nCommunity validation\nPolicy briefs"),
        ("Third-Party Monitoring", "Independent site verification, outcome validation and beneficiary feedback for hard-to-reach settings.", "Site verification\nOutput and outcome validation\nBeneficiary feedback\nRemote and GIS-supported monitoring"),
        ("Third-Party Implementation", "Sub-award management and direct service delivery for donors, UN agencies and prime contractors.", "Sub-award portfolio management\nPre-award due diligence\nDirect MHPSS, protection, livelihoods and climate delivery"),
        ("Compliance, Safeguarding and Quality Assurance", "Donor-aligned compliance, safeguarding, anti-fraud and quality systems.", "PSEAH systems\nAnti-fraud and counter-terrorism financing screening\nPre-award readiness\nData protection"),
        ("Surge Capacity and Rapid Deployment", "Pre-vetted multi-country technical specialists and field coordinators for emergencies and scope expansion.", "Rapid technical roster\nEmergency deployment\nField coordination"),
        ("Local Partner Capacity Strengthening", "Organizational development support for finance, governance, safeguarding and award readiness.", "Financial systems strengthening\nGovernance and policy development\nSafeguarding systems\nPre-award readiness coaching"),
    ]
    for order, (title, summary, deliverables) in enumerate(capabilities, 1):
        Capability.objects.update_or_create(
            slug=title.lower().replace("&", "and").replace(" ", "-").replace(",", ""),
            defaults={"title": title, "summary": summary, "deliverables": deliverables, "order": order, "is_published": True},
        )

    team = [
        ("Mukasa Moses Bwesige", "Founder and Chief Executive Officer", "director", "", "Provides strategic vision, leadership and cross-functional alignment."),
        ("Ronald Lukwago", "Head of Finance", "management", "", "Manages financial planning, budgeting and donor compliance."),
        ("Perez Malinz", "Head of Compliance, Legal and Talent Management", "management", "perezmalinzi@vertexhd.org", "Ensures legal and regulatory compliance and manages talent and HR policies."),
        ("Pius Kikomeko", "Head of PMEL", "management", "piuskikomeko@vertexhd.org", "Leads monitoring, evaluation, learning and impact assessment processes."),
        ("Resty Kyomukama", "Head of Operations and Field Coordination", "management", "restykyomukama@vertexhd.org", "Oversees field logistics, project implementation and coordination."),
    ]
    for order, (name, position, role, email, biography) in enumerate(team, 1):
        TeamMember.objects.update_or_create(
            slug=name.lower().replace(" ", "-"),
            defaults={"full_name": name, "position": position, "role_category": role, "public_email": email, "biography": biography, "order": order, "is_published": True},
        )

    coverage = [
        ("Uganda", "East Africa", "MHPSS, protection, livelihoods and peacebuilding."),
        ("Kenya", "East Africa", "Legal aid, community resilience and climate change."),
        ("Tanzania", "East Africa", "Refugee protection and disaster risk reduction."),
        ("Burundi", "Great Lakes", "Conflict mediation and GBV response."),
        ("Democratic Republic of Congo", "Great Lakes", "Child protection and trauma counselling."),
        ("Rwanda", "Great Lakes", "Transitional justice and mental health."),
        ("Mali", "Sahel", "Peacebuilding and economic resilience."),
        ("Central African Republic", "Central Africa", "Community-led MHPSS and psychosocial support."),
        ("Cameroon", "Central Africa", "Humanitarian response and MHPSS."),
        ("Nigeria", "West Africa", "Gender-based violence prevention and peacebuilding."),
        ("South Sudan", "East Africa", "Emergency response and reintegration support."),
    ]
    for country, region, description in coverage:
        Location.objects.update_or_create(
            country=country,
            region=region,
            city="",
            defaults={"description": description, "presence_type": "other", "is_published": True},
        )


def clear_seed(apps, schema_editor):
    CompanyInformation = apps.get_model("core", "CompanyInformation")
    CompanyInformation.objects.filter(pk=1).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_companyinformation_teammember_public_email"),
    ]
    operations = [
        migrations.RunPython(seed_company, clear_seed),
    ]
