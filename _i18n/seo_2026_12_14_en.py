"""SEO audit 14 Dec 2026: English source edits (direct-answer H2s, FAQ schema, titles, internal links).
Each replacement must match exactly once, so re-running fails loudly instead of doubling content."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def faq_item(q, a):
    return ('    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n'
            '        "text": %s\n      }\n    },\n') % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))

def edit(path, pairs):
    fn = os.path.join(ROOT, path)
    s = open(fn, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            sys.exit("%s: expected 1 match, found %d for: %s" % (path, n, old[:80]))
        s = s.replace(old, new)
    open(fn, "w", encoding="utf-8", newline="\n").write(s)
    print("edited", path)

FAQ_OPEN = '  "@type": "FAQPage",\n  "mainEntity": [\n'

# 1. Local Services Ads vs Google Ads: "how do you advertise locally on Google?"
Q1 = "How do you advertise locally on Google?"
A1 = ("You can advertise locally on Google in two main ways: Local Services Ads, where you pay per lead and Google can show a "
      "verification badge, or Google Ads Search campaigns, where you pay per click and choose your own keywords, areas and landing pages. "
      "Which one suits you depends on your category, your budget and how much control you want.")
edit("blog/local-services-ads-vs-google-ads.html", [
    (FAQ_OPEN, FAQ_OPEN + faq_item(Q1, A1)),
    ("    <h2>The differences that matter</h2>",
     "    <h2>%s</h2>\n    <p>%s</p>\n    <p>For a full explainer of the pay-per-lead format, read <a href=\"what-are-local-services-ads.html\">what Local Services Ads are and how they work</a>.</p>\n    <h2>The differences that matter</h2>" % (Q1, A1)),
])

# 2. Conversion tracking not working: "why clicks but no conversions?"
Q2 = "Why does Google Ads get clicks but no conversions?"
A2 = ("When Google Ads shows clicks but no conversions, the tracking is usually at fault before the ads are: the tag is missing from the "
      "confirmation page, carries the wrong label, is blocked by consent settings, or records into an action excluded from the Conversions column. "
      "Recent days can also look empty because Google Ads credits each conversion to the date of the click.")
edit("blog/google-ads-conversion-tracking-not-working.html", [
    (FAQ_OPEN, FAQ_OPEN + faq_item(Q2, A2)),
    ("    <h2>Before you change anything: is it actually broken?</h2>",
     "    <h2>%s</h2>\n\n    <p>%s</p>\n\n    <h2>Before you change anything: is it actually broken?</h2>" % (Q2, A2)),
])

# 3. Freelancer vs agency: "how do you find a good Google Ads freelancer?" + exact-anchor link to the new page
Q3 = "How do you find a good Google Ads freelancer?"
A3 = ("Look for a Google Ads freelancer who works inside an account you own, counts real calls and enquiries as conversions, and can show a "
      "similar account and what they changed. Ask for a short audit of your account before you hire, because it shows quickly whether they understand your business.")
edit("blog/google-ads-freelancer-vs-agency.html", [
    (FAQ_OPEN, FAQ_OPEN + faq_item(Q3, A3)),
    ("    <h2>Red flags, from either side</h2>",
     "    <h2>%s</h2>\n    <p>%s</p>\n    <h2>Red flags, from either side</h2>" % (Q3, A3)),
    ("<p>On Google Ads, you keep ownership of the account. My experience covers",
     "<p>I work as a <a href=\"../google-ads-freelancer.html\">Google Ads freelancer</a>, and you keep ownership of the account. My experience covers"),
    ('      <a href="../google-ads-management.html">Google Ads management<span>Search campaigns with call and form tracking.</span></a>',
     '      <a href="../google-ads-freelancer.html">Hire a Google Ads freelancer<span>How I run accounts, with every lead tracked to the keyword.</span></a>\n'
     '      <a href="../google-ads-management.html">Google Ads management<span>Search campaigns with call and form tracking.</span></a>'),
])

# 4. Audit checklist: title/meta + direct answer + at-a-glance checklist
T4 = "Google Ads Audit Checklist for Lead Gen: 6 Checks in Order"
D4 = ("A Google Ads audit checklist for accounts that run on calls and forms: six checks in order, from conversion tracking to search terms, from a real rebuild.")
D4_OLD = "Six checks, in order, for a Google Ads account that lives on calls and enquiry forms. Taken from rebuilding a dental clinic&#x27;s account."
Q4 = "What should a Google Ads audit checklist include?"
A4 = ("A Google Ads audit checklist should start upstream with verification, network settings, location targeting, negative keywords and "
      "conversion tracking, because bids and ad copy cannot fix an account that spends in the wrong places or records nothing. "
      "Only once those pass should it move on to bidding, ad copy and landing pages.")
fn = os.path.join(ROOT, "blog/google-ads-account-audit-lead-generation.html")
s = open(fn, encoding="utf-8").read()
s = s.replace("Google Ads Account Audit Checklist for Lead Generation</title>", T4 + "</title>")
s = re.sub(r'(<meta (?:name|property)="(?:og:title|twitter:title)" content=")Google Ads Account Audit Checklist for Lead Generation(")', r"\g<1>" + T4 + r"\2", s)
s = s.replace('"headline": "Google Ads Account Audit Checklist for Lead Generation"', '"headline": "%s"' % T4)
assert s.count(D4_OLD) >= 1, "audit description not found"
s = s.replace(D4_OLD, D4)
open(fn, "w", encoding="utf-8", newline="\n").write(s)
edit("blog/google-ads-account-audit-lead-generation.html", [
    (FAQ_OPEN, FAQ_OPEN + faq_item(Q4, A4)),
    ("    <h2>The six checks</h2>",
     "    <h2>%s</h2>\n    <p>%s</p>\n    <h2>The checklist at a glance</h2>\n    <ol class=\"steps\">\n"
     "      <li><b>Verification</b>No advertiser verification notice is open in the account.</li>\n"
     "      <li><b>Networks</b>Every Search campaign has the Display Network switched off.</li>\n"
     "      <li><b>Locations</b>Each campaign targets only the areas you serve, set to people in or regularly in those places.</li>\n"
     "      <li><b>Negative keywords</b>The last 30 days of search terms are reviewed and irrelevant ones added as negatives.</li>\n"
     "      <li><b>Conversions</b>Form submissions and calls are primary conversion actions, and both fire when you test them.</li>\n"
     "      <li><b>Structure</b>Each ad group covers one service, and its ads and landing page match that service.</li>\n"
     "    </ol>\n    <h2>The six checks</h2>" % (Q4, A4)),
])

# Internal links into the audit checklist + new freelancer page from the main service page
edit("google-ads-management.html", [
    ("<li><b>Audit first</b>I review the ad account, the website and the tracking, and find what is costing you money.",
     "<li><b>Audit first</b>I review the ad account, the website and the tracking against my <a href=\"blog/google-ads-account-audit-lead-generation.html\">Google Ads audit checklist</a>, and find what is costing you money."),
    ('      <a href="google-ads-for-dentists.html">Google Ads for dentists',
     '      <a href="google-ads-freelancer.html">Hire a Google Ads freelancer<span>What you get when I run your account.</span></a>\n'
     '      <a href="google-ads-for-dentists.html">Google Ads for dentists'),
])

# 7. Contextual link to the fake-purchases post
edit("blog/capi-duplicate-purchase-events-deduplication.html", [
    ("    <h2>How deduplication actually works</h2>",
     "    <p>Inflated purchase counts are the costly kind of tracking error, because they pull budget toward campaigns that look better than they are. "
     "If yours look too good, check whether your <a href=\"meta-pixel-reporting-fake-purchases.html\">Meta pixel is reporting purchases that never happened</a>.</p>\n\n"
     "    <h2>How deduplication actually works</h2>"),
])
print("done")
