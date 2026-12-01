"""Build the static Universal Services site into dist/."""

import json
from html import escape
from pathlib import Path
from shutil import copytree

from content import SERVICES

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ADDRESS = "Universal House, 263, Mangla Puri, Phase I, Palam Colony, New Delhi 110045, India"
MAP_URL = "https://www.google.com/maps/search/?api=1&amp;query=263%2C%20Mangla%20Puri%2C%20Phase%20I%2C%20Palam%20Colony%2C%20New%20Delhi%20110045"
COMPANY = "Universal HR Management & Legal Services Private Limited"
CIN = "U74140DL2012PTC239701"
PHONE = "+919773585017"
CONTACTS = [
    ("Salary & challan", "+91 97735 85017", PHONE),
    ("ESIC card, KYC & UAN", "+91 97735 85019", "+919773585019"),
    ("Documents collection", "+91 97735 85018", "+919773585018"),
]

ICONS = {
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "diagonal": '<path d="M6 18 18 6M8 6h10v10"/>',
    "pin": '<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
    "phone": '<path d="M8 3H5a2 2 0 0 0-2 2c0 8.8 7.2 16 16 16a2 2 0 0 0 2-2v-3l-5-2-2 2a13 13 0 0 1-6-6l2-2-2-5Z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-14 5h4m2 0h4"/>',
    "shield": '<path d="m12 22-1.2-.6C6.1 19 4 16.3 4 11V5l8-3 8 3v6c0 5.3-2.1 8-6.8 10.4L12 22Z"/><path d="m9 12 2 2 4-4"/>',
    "payroll": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18m-13 5h2m3 0h4"/>',
    "epf": '<path d="M12 22V11m0 4c-5 0-8-3-8-8 5 0 8 3 8 8Zm0-4c0-5 3-8 8-8 0 5-3 8-8 8Z"/>',
    "esic": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8m-4-4h8"/>',
    "labour-compliance": '<path d="M12 3v17m-5 1h10M5 7h14M5 7l-3 7h6L5 7Zm14 0-3 7h6l-3-7Z"/>',
    "hr-management": '<circle cx="9" cy="8" r="3"/><path d="M3 21v-2a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v2m1-16a3 3 0 0 1 0 6m2 4a5 5 0 0 1 3 4v2"/>',
    "compliance-advisory": '<path d="M5 21h14V6h-4l-1-3h-4L9 6H5v15Z"/><path d="m9 13 2 2 4-4"/>',
    "check": '<path d="m5 12 4 4L19 6"/>',
    "plus": '<path d="M5 12h14m-7-7v14"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
}


def icon(name, size=24):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.65" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


def brand():
    return '''<a class="brand" href="/" aria-label="Universal Services home">
      <span class="brand-mark" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 32 32" fill="none">
        <path d="M7 7v12a9 9 0 0 0 18 0V7M7 12l9 6 9-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="m13 8 3 2 3-2" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      </svg></span>
      <span class="brand-text"><strong>Universal</strong><span>Services</span></span>
    </a>'''


def header():
    return f'''<a class="skip" href="#main">Skip to content</a>
    <div class="utility"><div class="wrap utility-inner">
      <span>{icon("pin", 14)} New Delhi, India</span>
      <div><span>{icon("clock", 14)} Mon–Fri, 10 AM–6 PM IST</span>
      <a href="tel:{PHONE}">{icon("phone", 14)} +91 97735 85017</a></div>
    </div></div>
    <header class="header"><div class="wrap navigation">
      {brand()}
      <button class="menu-toggle" type="button" aria-controls="navigation-links" aria-expanded="false" hidden>{icon("menu")} <span>Menu</span></button>
      <nav id="navigation-links" class="nav-links" aria-label="Main navigation">
        <a href="/#services">Services</a><a href="/#about">About us</a><a href="/#industries">Industries</a><a href="/#faq">FAQs</a>
        <a class="mobile-contact" href="/#contact">Contact</a>
      </nav>
      <a class="button header-cta" href="/#contact">Get in touch {icon("diagonal", 16)}</a>
    </div></header>'''


def footer():
    return f'''<footer class="footer">
      <div class="wrap footer-grid">
        <div>{brand()}<p>{escape(COMPANY)}</p><p>CIN {CIN}</p></div>
        <div><h2>Explore</h2><a href="/#services">Our services</a><a href="/#about">About us</a><a href="/#industries">Industries</a><a href="/#faq">FAQs</a></div>
        <div><h2>Visit us</h2><address>{ADDRESS}</address><a href="{MAP_URL}" target="_blank" rel="noopener">Get directions {icon("diagonal", 14)}</a></div>
      </div>
      <div class="wrap footer-base"><small>&copy; Universal Services</small><a href="/#contact">Contact us</a></div>
    </footer>'''


def page(title, description, body, *, home=False):
    schema = ""
    preload = ""
    if home:
        organization = {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Universal Services",
            "legalName": COMPANY,
            "foundingDate": "2012-08-01",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "263, Mangla Puri, Phase I, Palam Colony",
                "addressLocality": "New Delhi",
                "postalCode": "110045",
                "addressCountry": "IN",
            },
        }
        schema = f'<script type="application/ld+json">{json.dumps(organization)}</script>'
        preload = '<link rel="preload" href="/assets/hero.webp" as="image">'
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#102b46">
  <link rel="icon" href="/assets/universal-mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/styles.css">
  <script src="/assets/site.js" defer></script>
  {preload}
  {schema}
</head>
<body>
  {header()}
  <main id="main" tabindex="-1">{body}</main>
  {footer()}
</body>
</html>
'''


def service_cards():
    return "".join(
        f'''<a class="service-card" href="/services/{service['slug']}/">
          <span class="service-icon">{icon(service['slug'])}</span>
          <h3>{escape(service['title'])}</h3>
          <p>{escape(service['summary'])}</p>
          <span class="service-link">Learn more {icon("arrow", 17)}</span>
        </a>'''
        for service in SERVICES
    )


def faq_section():
    questions = [
        ("Can I outsource just payroll or EPF and ESIC work?", "Yes. Call us to discuss the specific tasks you need help with and agree on a scope for your establishment."),
        ("Can you help newly registered employers?", "We can discuss registration and onboarding assistance based on the requirements that apply to your establishment."),
        ("How are fees decided?", "We provide a quote based on your headcount, the services you need and how often you need them."),
        ("Can employees contact you directly?", "Employees can use the relevant support line if their employer has authorised direct contact."),
    ]
    return "".join(
        f'<details><summary>{escape(question)}<span>{icon("plus", 20)}</span></summary><p>{escape(answer)}</p></details>'
        for question, answer in questions
    )


def contact_cards():
    return "".join(
        f'''<a class="contact-card" href="tel:{number}">
          <span>{icon("phone", 20)}</span><div><h3>{escape(label)}</h3><p>{display}</p></div>{icon("diagonal", 18)}
        </a>'''
        for label, display, number in CONTACTS
    )


def homepage():
    return f'''
    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap hero-inner">
        <div class="hero-copy">
          <p class="eyebrow"><span></span> HR · PAYROLL · STATUTORY COMPLIANCE</p>
          <h1 id="hero-title">Simplifying HR.<br><em>Strengthening<br class="desktop-break"> compliance.</em></h1>
          <p class="hero-description">Practical support with payroll, employee records, EPF and ESIC for employers in Delhi.</p>
          <div class="hero-actions">
            <a class="button primary" href="#contact">Request a consultation {icon("arrow", 18)}</a>
            <a class="button outline" href="#services">Explore services {icon("diagonal", 16)}</a>
          </div>
        </div>
      </div>
    </section>
    <section class="trust-strip" aria-label="Company at a glance">
      <div class="wrap trust-grid">
        <div>{icon("calendar")}<span><strong>Established in 2012</strong><small>Business &amp; management consultancy</small></span></div>
        <div>{icon("pin")}<span><strong>Based in New Delhi</strong><small>Palam Colony, Delhi 110045</small></span></div>
        <div>{icon("shield")}<span><strong>Employer support</strong><small>Payroll, EPF and ESIC</small></span></div>
      </div>
    </section>
    <section class="section services" id="services">
      <div class="wrap">
        <p class="eyebrow section-label"><span></span> WHAT WE DO</p>
        <div class="section-heading service-heading">
          <h2>HR and compliance services</h2>
          <p>Get help with monthly payroll, statutory contributions and the employee records behind them.</p>
        </div>
        <div class="services-grid">{service_cards()}</div>
      </div>
    </section>
    <section class="section" id="about">
      <div class="wrap about-grid">
        <div class="about-photo" role="img" aria-label="Colleagues reviewing documents in an office"></div>
        <div>
          <p class="eyebrow section-label"><span></span> ABOUT UNIVERSAL SERVICES</p>
          <h2>Clear processes for everyday HR</h2>
          <p>Based in New Delhi and established in 2012, Universal HR Management &amp; Legal Services Private Limited helps employers manage HR administration and recurring compliance requirements.</p>
          <ul class="check-list">
            <li>{icon("check", 17)} A point of contact for routine HR and compliance queries</li>
            <li>{icon("check", 17)} Structured payroll and documentation workflows</li>
            <li>{icon("check", 17)} Support with employee registrations and recurring filings</li>
          </ul>
          <a class="text-link" href="#contact">Talk to our team {icon("arrow", 18)}</a>
        </div>
      </div>
    </section>
    <section class="section industries" id="industries">
      <div class="wrap">
        <p class="eyebrow section-label"><span></span> INDUSTRIES</p>
        <div class="section-heading service-heading">
          <h2>Support for different workforces</h2>
          <p>Tell us about your workforce, locations and obligations so we can discuss what support fits.</p>
        </div>
        <ul class="industry-list">
          <li>Manufacturing &amp; factories</li><li>Logistics &amp; warehousing</li><li>Staffing &amp; facilities</li>
          <li>Retail &amp; hospitality</li><li>Healthcare &amp; education</li><li>Professional services &amp; SMEs</li>
        </ul>
      </div>
    </section>
    <section class="section process">
      <div class="wrap">
        <p class="eyebrow section-label"><span></span> HOW IT WORKS</p>
        <h2>From consultation to monthly support</h2>
        <ol class="process-grid">
          <li><h3>Discuss your needs</h3><p>We review your workforce, payroll cycle and compliance requirements.</p></li>
          <li><h3>Agree on scope</h3><p>We confirm responsibilities and share a checklist for onboarding.</p></li>
          <li><h3>Validate records</h3><p>We review inputs and documentation before the first cycle.</p></li>
          <li><h3>Review each cycle</h3><p>We coordinate agreed processing, reporting and follow-up.</p></li>
        </ol>
      </div>
    </section>
    <section class="section faq" id="faq">
      <div class="wrap faq-grid">
        <div><p class="eyebrow section-label"><span></span> FAQs</p><h2>Common questions</h2></div>
        <div class="faq-items">{faq_section()}</div>
      </div>
    </section>
    <section class="section contact" id="contact">
      <div class="wrap contact-grid">
        <div>
          <p class="eyebrow"><span></span> CONTACT US</p>
          <h2>Request a consultation</h2>
          <p>Call the department that can help with your enquiry. For a new payroll or compliance consultation, start with the Salary &amp; Challan line.</p>
          <p class="contact-hours">{icon("clock", 18)} Monday–Friday, 10 AM–6 PM IST</p>
          <a class="text-link" href="{MAP_URL}" target="_blank" rel="noopener">{icon("pin", 18)} Directions to Universal House {icon("diagonal", 15)}</a>
        </div>
        <div class="contact-cards">{contact_cards()}</div>
      </div>
    </section>
    '''


def service_page(service):
    title = escape(service["title"])
    deliverables = "".join(f'<li>{icon("check", 18)} {escape(item)}</li>' for item in service["bullets"])
    return f'''
    <section class="detail-hero">
      <div class="wrap">
        <nav aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/#services">Services</a></nav>
        <span class="service-icon">{icon(service["slug"])}</span>
        <h1>{title}</h1>
        <p>{escape(service["introduction"])}</p>
        <a class="button primary" href="/#contact">Request a consultation {icon("arrow", 18)}</a>
      </div>
    </section>
    <section class="section detail-content"><div class="wrap detail-grid">
      <div><h2>What we can discuss</h2><ul class="check-list">{deliverables}</ul></div>
      <aside><h2>Talk to our team</h2><p>Share the type of support you need so we can discuss scope and next steps.</p><a class="text-link" href="/#contact">View department contacts {icon("arrow", 18)}</a></aside>
    </div></section>
    '''


def write_page(path, html):
    target = DIST / path / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


def build():
    copytree(ROOT / "assets", DIST / "assets", dirs_exist_ok=True)
    write_page("", page(
        "Payroll, PF & ESIC Consultants in Delhi | Universal Services",
        "Universal Services provides payroll, EPF, ESIC and HR compliance support for employers in New Delhi.",
        homepage(),
        home=True,
    ))
    for service in SERVICES:
        write_page(f"services/{service['slug']}", page(
            f"{service['title']} | Universal Services",
            service["summary"],
            service_page(service),
        ))


if __name__ == "__main__":
    build()
