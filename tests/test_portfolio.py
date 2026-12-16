"""Browser acceptance tests against a rendered website or deployed release."""
import argparse
import contextlib
import functools
import http.server
import pathlib
import threading
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import sync_playwright, expect

ROOT = pathlib.Path(__file__).resolve().parents[1]
CATEGORIES = ("selected-projects", "research-initiatives", "applications-ai", "data-science", "data-engineering", "teaching")
TITLES = ("AI Governance Lab", "ExamPrep", "IAbestado", "Customer Satisfaction Program",
          "Recommendation System Impact", "Data Lake & Ingestion",
          "Analytical Warehouse", "Data Quality & Observability", "Historical Data Modeling", "Foundations for Causal Inference")

@contextlib.contextmanager
def local_site():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / "_site"))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

def verify(base, sha=None):
    base = base.rstrip("/") + "/"
    def url(path=""):
        result = urljoin(base, path)
        return result + ("?release=" + sha if sha else "")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for width, height in [(1440, 1000), (390, 844)]:
                context = browser.new_context(viewport={"width": width, "height": height},
                    extra_http_headers={"Cache-Control": "no-cache", "Pragma": "no-cache"})
                page = context.new_page()
                origin = urlsplit(base).netloc
                page.route("**/*", lambda route: route.continue_() if urlsplit(route.request.url).netloc == origin else route.abort())
                response = page.goto(url(), wait_until="load")
                assert response and response.ok, f"Homepage HTTP response: {response}"
                if sha:
                    release = context.request.get(url("release.txt"))
                    assert release.ok and release.text().strip() == sha, "Wrong deployed release"
                cards = page.locator(".portfolio-project-card")
                expect(cards).to_have_count(len(TITLES))
                assert cards.locator("h4").all_text_contents() == list(TITLES)
                for card in cards.all():
                    expect(card).to_be_visible()
                    assert card.evaluate("(e) => e.getBoundingClientRect().width") > 100
                    assert card.locator(".project-card-link").count() == 1
                for grid in page.locator(".portfolio-project-grid").all():
                    assert grid.evaluate("(e) => getComputedStyle(e).display") == "grid"
                    columns = grid.evaluate("(e) => getComputedStyle(e).gridTemplateColumns.split(' ').length")
                    assert columns == (2 if width == 1440 else 1), f"Wrong grid columns at {width}: {columns}"
                expect(page.locator(".education-card")).to_have_count(2)
                expect(page.locator(".education-ufrj")).to_contain_text("Global Pre-MBA Leadership Program")
                expect(page.locator(".journey-current .journey-copy span")).to_have_text("Current focus")
                expect(page.locator(".governance-card")).to_contain_text("Governance of AI")
                expect(page.locator(".governance-card")).to_contain_text("AI for Governance")
                pillars = page.locator(".gov-pillars > div")
                expect(pillars).to_have_count(2)
                first, second = [pillar.bounding_box() for pillar in pillars.all()]
                assert first and second and second["y"] >= first["y"] + first["height"] - 1, "Governance pillars must stack vertically"
                if width == 1440:
                    visual = page.locator(".governance-card .governance-thumbnail").bounding_box()
                    body = page.locator(".governance-card .project-card-body").bounding_box()
                    assert visual and body and visual["width"] < body["width"], "Governance narrative must be wider"
                expect(page.locator(".teaching-card")).to_contain_text("WORK IN PROGRESS")
                teaching_image = page.locator(".teaching-thumbnail img")
                expect(teaching_image).to_be_visible()
                assert teaching_image.evaluate("(e) => e.complete && e.naturalWidth > 0"), "Teaching thumbnail missing"
                assert page.locator(".featured-project-card").count() == 2
                logo = page.locator(".project-brand-thumbnail img")
                expect(logo).to_be_visible()
                assert logo.evaluate("(e) => e.complete && e.naturalWidth > 0"), "Logo missing or corrupt"
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"Horizontal overflow at {width}"
                if width == 390:
                    toggle = page.locator("#quarto-header .navbar-toggler")
                    if toggle.is_visible():
                        toggle.click()
                expect(page.locator("#quarto-header a[href*='mentoria/']")).to_have_count(0)
                expect(page.locator("#quarto-header .nav-link").filter(has_text="Mentorship")).to_have_count(0)
                menu = page.locator("#quarto-header .dropdown-toggle").filter(has_text="Projects")
                expect(menu).to_be_visible()
                menu.click()
                for category in CATEGORIES:
                    link = page.locator(f'#quarto-header .dropdown-item[href$="#{category}"]')
                    expect(link).to_be_visible()
                    assert int(link.evaluate("(e) => getComputedStyle(e).fontWeight")) >= 700, f"Category not bold: {category}"
                for title in TITLES:
                    link = page.locator("#quarto-header .dropdown-item").filter(has_text=title)
                    expect(link).to_be_visible()
                    assert int(link.evaluate("(e) => getComputedStyle(e).fontWeight")) < 700, f"Project unexpectedly bold: {title}"
                exam_menu = page.locator("#quarto-header .dropdown-item").filter(has_text="ExamPrep")
                exam_card = cards.filter(has_text="ExamPrep").locator(".project-card-link")
                assert exam_menu.evaluate("(e) => e.href") == exam_card.evaluate("(e) => e.href"), "ExamPrep destinations differ"
                for path, selector in [("projects/exam-prep.html", ".data-model")]:
                    response = page.goto(url(path), wait_until="load")
                    assert response and response.ok, f"Missing page: {path}"
                    expect(page.locator(selector).first).to_be_visible()
                    if path.startswith("projects/"):
                        screenshot = page.locator(".project-hero-image")
                        expect(screenshot).to_be_visible()
                        assert screenshot.evaluate("(e) => e.complete && e.naturalWidth > 0"), "ExamPrep hero screenshot missing"
                        demo = page.locator(".project-hero-actions .btn-primary")
                        expect(demo).to_be_visible()
                        assert demo.get_attribute("href") == "https://caiocvelasco-exam-prep.share.connect.posit.cloud/"
                        flow = page.locator(".examprep-workflow")
                        expect(flow).to_be_visible()
                        expect(flow.locator(".architecture-silver .architecture-node")).to_have_count(2)
                        expect(flow.locator(".workflow-artifacts").filter(has_text="Supporting artifacts")).to_contain_text("Quarantine")
                        expect(flow.locator(".workflow-tables code")).to_have_count(3)
                        ingestion = flow.locator(".workflow-ingestion")
                        expect(ingestion.locator(".architecture-node")).to_have_count(3)
                        for label in ("Schema validation", "Transactional batch insertion", "Question-ID idempotency", "ON CONFLICT DO NOTHING", "duplicate content"):
                            expect(ingestion).to_contain_text(label)
                        expect(page.locator("main")).to_contain_text("logical architectural layers")
                        expect(flow).to_contain_text("OLTP")
                        expect(flow).to_contain_text("OLAP")
                        expect(flow).to_contain_text("SEMANTIC LAYER")
                        expect(page.locator("h2").filter(has_text="AI Governance")).to_be_visible()
                        expect(page.locator("pre").filter(has_text="ai_in_production_app")).to_be_visible()
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"ExamPrep horizontal overflow at {width}"

                for path in ("mentoria/", "mentoria/index.html"):
                    archived = context.request.get(url(path))
                    assert archived.status in (404, 410), f"Archived mentorship still served: {path} HTTP {archived.status}"

                print(f"PASS: {width}px — ten cards, education, thumbnails, grid, logo, menu weights, links, ExamPrep and mentorship archive")
                context.close()
        finally:
            browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url")
    parser.add_argument("--sha")
    args = parser.parse_args()
    if args.url:
        verify(args.url, args.sha)
    else:
        with local_site() as base:
            verify(base)
