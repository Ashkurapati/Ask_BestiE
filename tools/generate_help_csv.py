import csv, os

PORTALS = [
    {
        "portal": "Approvals, Brand, Campaign, Data Ops Intake",
        "desc": "Adds requests to queue for prioritization, approval, and routing to appropriate execution team(s).",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/34",
        "items": [
            "Audit request",
            "Brand and content creative",
            "Campaign maintenance",
            "Compliance review",
            "Data ops",
            "Direct mail art release",
            "Direct mail non-art release",
            "Email campaign request",
        ],
    },
    {
        "portal": "Dialer & WFM Services",
        "desc": "Fix Dialer/WFM account problems, reset passwords, get support.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/7",
        "items": [
            "Get dialer or WFM support",
            "Fix a dialer with WFM",
            "Reset dialer or WFM password",
        ],
    },
    {
        "portal": "Facilities Services",
        "desc": "Event/Meeting, Permanent Desk, Employee Badge, Visitor Badge and more.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/6",
        "items": [
            "Event/Meeting Request",
            "Permanent Desk Request",
            "Report a Maintenance Issue",
            "Facilities Questions",
            "Employee Badge Request",
            "Visitor Badge Request",
            "Baby Gift",
            "Bereavement Request",
        ],
    },
    {
        "portal": "Enterprise Risk Management",
        "desc": "Centralizes risks, enhances mitigation, supports GRC compliance tracking enterprise-wide.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/32",
        "items": ["Open an ERM potential issue here"],
    },
    {
        "portal": "Human Resources Services",
        "desc": "On/Offboarding, job change, HR, benefits, payroll, PX, company comms.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/5",
        "items": [
            "BE Payroll","BE Benefits","Best Egg Policies",
            "BE Org Info","BE Perks","BE Systems/Portals",
        ],
    },
    {
        "portal": "Intake Requests (DAAT)",
        "desc": "Access intake forms to submit ideas, problems, or requests (Product/DAAT).",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/21",
        "items": [
            "Product intake requests",
            "MLOps intake requests",
            "Data requests",
            "Tech requests",
        ],
    },
    {
        "portal": "InfoSec Service Desk",
        "desc": "App Access/Removals, Email Release, Tech Risk IMR, Home Printing and more.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/3",
        "items": [
            "Common requests",
            "Logins and accounts",
            "Security Operations",
            "Tech Risk",
        ],
    },
    {
        "portal": "Internet & Communications",
        "desc": "Internal comms, intranet content updates, and calendar updates.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/20",
        "items": [
            "Internal Communications Request",
            "Intranet Content Updates",
            "Calendar Update Requests",
        ],
    },
    {
        "portal": "SRE Production Support",
        "desc": "Incidents and service requests to ensure optimal system performance.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/12",
        "items": [
            "Financial Service Request",
            "IT Service Request",
            "Report an Incident",
        ],
    },
    {
        "portal": "Technology Change Request",
        "desc": "Submit a request to make changes to Best Egg's Production environments.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/26",
        "items": ["Request a Change"],
    },
    {
        "portal": "Tech Team Transformations (TTT)",
        "desc": "Submit transformation suggestions and ideas.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/33",
        "items": ["Process Optimization Opportunity Intake Form"],
    },
    {
        "portal": "Atlassian Request Intake",
        "desc": "Raise requests for Atlassian enhancements.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/35",
        "items": ["Intake for Atlassian enhancements"],
    },
    {
        "portal": "TSYS Card Intake",
        "desc": "Raise TSYS Card Intake requests.",
        "url": "https://bestegg.atlassian.net/servicedesk/customer/portal/68",
        "items": [
            "Card Account Questions/Reviews",
            "Account Adjustments",
            "Pull Reports",
            "Info Request",
            "Change Request",
            "Research Issues",
            "Bank Findings or Audit Reviews",
            "Changes/Info for Card Assets/Materials",
        ],
    },
]

OUT = os.path.join(os.path.dirname(__file__), "..", "db", "seed", "help_docs.csv")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["title","url","content"])
    for p in PORTALS:
        for item in p["items"]:
            title = f"{item}"
            url = p["url"]
            content = f"{item} — Portal: {p['portal']}. {p['desc']}"
            w.writerow([title, url, content])

print(f"Wrote {OUT}")
