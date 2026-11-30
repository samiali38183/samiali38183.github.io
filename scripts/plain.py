"""New home and projects index (2026-11-30). Replaces the card/infographic layout with a plain list."""
from html import escape as esc

GH = "https://github.com/samiali38183"

# slug: (name, area, one-paragraph description, extra link or None)
PLAIN = {
    "injectbench": ("InjectBench", "AI agent security",
                    "A prompt-injection benchmark for an email assistant that reads untrusted documents. I compared five defenses over 144 attack runs each. A gate that checks every tool call before it runs cut leaks from 96 to 8, and the assistant finished about as many tasks as before (72 vs. 73).",
                    None),
    "tripline": ("tripline", "Detection engineering",
                 "A CI check for Sigma detection rules. It replays recorded attack logs through the rules on every change and fails the build when a rule that should fire stays quiet. On one Linux recording the stock SigmaHQ setuid rule missed both attack events. The rule I wrote caught both.",
                 ("Coverage report", "https://samiali38183.github.io/tripline/")),
    "sinkline": ("sinkline", "Application security",
                 "A static taint analyzer for Python web apps. It follows request data across functions and files and reports when it reaches a SQL, shell or file call. On a held-out set of 219 labeled bugs from CodeQL's tests it found 88 at 77% precision. Bandit found 34 and Semgrep 53.",
                 ("Sample report", "https://samiali38183.github.io/sinkline/")),
    "kevgate": ("kevgate", "Vulnerability management",
                "An API that ranks scanner findings by what to patch first, weighing CISA's Known Exploited Vulnerabilities list, EPSS, CVSS and how important the asset is. On a Trivy scan of four old public images (1,112 findings) it put all 10 known-exploited CVEs in the top 10.",
                None),
    "call-kettle": ("call-kettle", "AI agent security",
                    "The backend for an AI phone receptionist. The model can only ask to book or cancel an appointment. Server code decides whether each request is allowed, so a caller who talks the model into something still hits the check. 48 scripted test cases, including attacks, all got the expected decision.",
                    None),
    "vulnlab": ("vulnlab", "Application security",
                "Three small vulnerable Flask apps (SSRF through a redirect, SQL injection in ORDER BY, an IDOR), each with tests that exploit the bug and a fix that the same tests confirm.",
                None),
    "kevgate-admit": ("kevgate-admit", "Kubernetes, Go",
                      "A Kubernetes admission webhook that looks up an image's scan report and denies or warns on workloads with known-exploited findings. Tested on a kind cluster in CI.",
                      None),
    "fuzzdiff": ("fuzzdiff", "Memory safety, Rust",
                 "picohttpparser ported from C to safe Rust. I fed the C original and my port the same 2,000,000 inputs and they agreed on every one.",
                 None),
    "kev-risk-prioritization": ("kev-risk-prioritization", "Vulnerability management",
                                "A short Python script that ranks findings with known-exploited ones first. kevgate is the fuller version of the same idea.",
                                None),
}
FEATURED = ["injectbench", "tripline", "sinkline", "kevgate", "call-kettle"]
MORE = ["vulnlab", "kevgate-admit", "fuzzdiff", "kev-risk-prioritization"]


def _item(slug: str, level: str = "h3") -> str:
    name, area, text, extra = PLAIN[slug]
    links = [f'<a href="/projects/{slug}/">Write-up</a>']
    if slug != "injectbench":
        links.append(f'<a href="{GH}/{slug}">Source</a>')
    if extra:
        links.append(f'<a href="{extra[1]}">{esc(extra[0])}</a>')
    return (f'<li><{level}><a href="/projects/{slug}/">{esc(name)}</a></{level}>'
            f'<p class="kind">{esc(area)}</p><p>{esc(text)}</p>'
            f'<p class="links">{" ".join(links)}</p></li>')


def home(P, ctx: dict) -> str:
    feats = "".join(_item(s) for s in FEATURED)
    more = "".join(f'<li><a href="/projects/{s}/">{esc(PLAIN[s][0])}</a>: {esc(PLAIN[s][2])}</li>' for s in MORE)
    bullets = "".join(f"<li>{esc(b)}</li>" for b in P.EXPERIENCE)
    return f"""<section class="home-intro" aria-labelledby="top">
<h1 id="top">Sami Ali</h1>
<p class="headline">{esc(P.HEADLINE)}</p>
<p>{esc(P.INTRO)}</p>
<p class="actions"><a href="#work">Projects</a> <a href="/resume.pdf">Résumé (PDF)</a> <a href="{GH}">GitHub</a> <a href="mailto:{P.EMAIL}">{P.EMAIL}</a></p>
</section>

<section class="home-sec" aria-labelledby="work">
<h2 id="work">Projects</h2>
<ul class="plist">{feats}</ul>
<h3>Smaller projects</h3>
<ul>{more}</ul>
</section>

<section class="home-sec" aria-labelledby="exp">
<h2 id="exp">Experience</h2>
<p><strong>Vulnerability Assessment Team intern</strong>, U.S. Department of Homeland Security (CBP), HS-POWER program. Ashburn, VA. Summer 2026.</p>
<ul>{bullets}</ul>
</section>

<section class="home-sec" aria-labelledby="edu">
<h2 id="edu">Education and certifications</h2>
<p>George Mason University, B.S. Information Technology with a Cybersecurity minor, expected May 2028.</p>
<p>CompTIA Security+ (SY0-701). AWS Certified Cloud Practitioner.</p>
</section>

<section class="home-sec" aria-labelledby="contact">
<h2 id="contact">Contact</h2>
<p class="contact-line">{P.copy_email("big")}</p>
<p><a href="{GH}">GitHub</a> &middot; <a href="{P.LINKEDIN}">LinkedIn</a> &middot; <a href="/resume.pdf">Résumé (PDF)</a></p>
</section>"""


def projects_index(P, ctx: dict) -> str:
    items = "".join(_item(s, "h2") for s in FEATURED + MORE)
    return f"""<div class="home-sec" style="padding-top:0">
<h1>Projects</h1>
<p>Security tools and experiments I've built, mostly in detection engineering, application security and vulnerability management. Each write-up covers how it works, what I measured and where it falls short.</p>
<ul class="plist">{items}</ul>
</div>"""
