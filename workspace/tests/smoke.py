"""Optional UI smoke tests: pip install playwright; install Chromium; run from repo root."""
import pathlib, subprocess, time, tempfile, os
from playwright.sync_api import sync_playwright
server=subprocess.Popen(["python3","-m","http.server","8765","--bind","127.0.0.1"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(**({"executable_path":os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}),args=["--no-sandbox"])
        page=browser.new_page(accept_downloads=True)
        errors=[]; requests=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("request",lambda r: requests.append(r.url))
        page.goto("http://127.0.0.1:8765")
        assert page.locator("nav button svg.ui-icon").count()==19
        assert page.locator(".path-list button").count()==7
        assert page.locator("#sidebar").is_hidden()
        assert page.locator(".path-hero").is_visible()
        assert page.locator("svg.ui-icon:not([aria-hidden='true'])").count()==0
        assert page.locator("#save svg.ui-icon").count()==1
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=guide]").click()
        assert page.locator(".guide-step").count()==7
        page.locator(".guide-nav button").last.click()
        page.locator(".guide-nav button").last.click()
        assert page.locator(".upload-drop").is_visible()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=cloud]").click()
        assert page.locator(".cloud-status").is_visible()
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#demo").click()
        page.locator(".source-options > summary").click()
        assert page.locator(".import-strip").is_visible()
        page.locator(".source-options > summary").click()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=citations]").click()
        assert "مرندی" in page.locator(".citation-card .citation-preview").inner_text()
        assert "علی" not in page.locator(".citation-card .citation-preview").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=coding]").click()
        assert "وظایف و اختیارات" in page.locator("#title").input_value()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=themes]").click()
        assert "وظایف و اختیارات" in page.locator("#workspace").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=integrations]").click()
        assert page.locator("#workspace").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=agreement]").click()
        assert "1.000" not in page.locator("#workspace").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=analytics]").click()
        assert page.locator("progress").count()==63
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=retrieval]").click()
        assert page.locator(".evidence").count()==94
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=sources]").click()
        assert page.locator(".evidence").count()==22
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=report]").click()
        assert page.locator("#evidence-report tbody tr").count()==94
        assert page.locator("#table-findings tbody tr").count()==104
        assert page.locator("#table-hierarchy tbody tr").count()==63
        page.locator("#en").click()
        assert "Research report" in page.locator("#workspace").inner_text()
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#new").click()
        page.locator("#modal input").fill("Synthetic study")
        page.locator("#confirm").click()
        assert page.locator("html").get_attribute("lang")=="en"
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#add-doc").click()
        page.locator("#modal input").nth(0).fill("Synthetic test")
        page.locator("#modal textarea").fill("First segment\nSecond segment")
        page.locator("#confirm").click()
        assert page.locator(".segment").count()==2
        page.get_by_role("button",name="New code",exact=True).click()
        page.locator("#modal input").first.fill("Example code")
        page.locator("#modal textarea").fill("Synthetic definition")
        page.locator("#confirm").click()
        page.get_by_role("button",name="Example code",exact=True).click()
        assert page.get_by_role("button",name="Example code",exact=True).get_attribute("aria-pressed")=="true"
        # The sample and synthetic study are independent. Switch and return without discarding changes.
        project=page.locator("#project-switch").input_value()
        sample=page.locator("#project-switch option").first.get_attribute("value")
        assert project!=sample
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#project-switch").select_option(sample)
        assert page.locator(".segment").count()==94
        assert page.locator("#workspace").get_by_role("button",name="Example code",exact=True).count()==0
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#project-switch").select_option(project)
        assert page.locator(".segment").count()==2
        # switching clears selection; select the coded excerpt again
        page.locator(".segment").first.click()
        assert page.get_by_role("button",name="Example code",exact=True).get_attribute("aria-pressed")=="true"
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#title").fill("Independent synthetic project")
        page.locator("#workspace-save").click()
        page.locator("#modal input").nth(0).fill("a-strong-test-passphrase")
        page.locator("#modal input").nth(1).fill("a-strong-test-passphrase")
        with page.expect_download() as wdl:
            page.locator("#confirm").click()
        with tempfile.TemporaryDirectory() as wtmp:
            archive=pathlib.Path(wtmp)/"projects.otw";wdl.value.save_as(archive)
            assert "Independent synthetic project" not in archive.read_text()
            page.reload()
            page.locator("#file").set_input_files(archive)
            page.locator("#modal input").fill("a-strong-test-passphrase")
            page.locator("#confirm").click()
            page.wait_for_selector("dialog",state="hidden")
            assert page.locator("#project-switch option").count()==2
            assert page.locator("#title").input_value()=="Independent synthetic project"
            assert page.locator(".segment").count()==2
        page.locator("#save").click()
        page.locator("#modal input").nth(0).fill("a-strong-test-passphrase")
        page.locator("#modal input").nth(1).fill("a-strong-test-passphrase")
        with page.expect_download() as dl:
            page.locator("#confirm").click()
        download=dl.value
        with tempfile.TemporaryDirectory() as tmp:
            file=pathlib.Path(tmp)/"test.otx";download.save_as(file)
            assert "First segment" not in file.read_text()
            page.locator("#file").set_input_files(file)
            page.locator("#modal input").fill("a-strong-test-passphrase")
            page.locator("#confirm").click()
            page.wait_for_selector("dialog",state="hidden")
            assert "First segment" in page.locator("#workspace").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=citations]").click()
        assert page.locator("#workspace").get_by_role("combobox").count()==2
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=visuals]").click()
        assert page.locator("canvas").count()==1
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=translation]").click()
        assert page.locator("#workspace").get_by_role("combobox").count()>=3
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=agreement]").click()
        assert page.get_by_role("button",name="Export encrypted reviewer copy").is_visible()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=settings]").click()
        assert page.get_by_role("combobox",name="Interface language").input_value()=="en"
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=sources]").click()
        page.get_by_role("button",name="Group & attributes").click()
        page.locator("#modal input").fill("Interviews")
        page.locator("#modal textarea").fill("Region=North")
        page.locator("#confirm").click()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=advanced]").click()
        page.get_by_role("button",name="Run query").click()
        assert "2 results" in page.locator("#workspace").inner_text()
        page.get_by_role("button",name="Calculate frequency").click()
        assert "segment" in page.locator("#workspace").inner_text()
        page.get_by_label("Record a methodological decision").fill("Synthetic journal entry")
        page.get_by_role("button",name="Add dated entry").click()
        assert "Synthetic journal entry" in page.locator("#workspace").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=coding]").click()
        page.locator(".segment").first.click()
        page.get_by_text("Exact quotation and in-vivo coding",exact=True).click()
        selection=page.locator(".quote-selector")
        selection.evaluate("(e) => {e.focus(); e.setSelectionRange(0,5)}")
        page.get_by_role("button",name="In-vivo code").click()
        assert page.locator(".segment").count()==3
        assert page.get_by_role("button",name="First",exact=True).get_attribute("aria-pressed")=="true"
        page.get_by_text("Exact quotation and in-vivo coding",exact=True).click()
        assert page.locator(".quote-highlight mark").count()==1
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=agreement]").click()
        assert page.get_by_label("Agreement unit scope").input_value()=="original"
        assert "Review is incomplete" in page.locator("#workspace").inner_text()
        page.get_by_label("Agreement unit scope").select_option("all")
        assert "Overlapping quotations" in page.locator("#workspace").inner_text()
        page.once("dialog",lambda d:d.accept())
        with page.expect_download() as adl:
            page.get_by_role("button",name="Export agreement and coverage CSV").click()
        assert adl.value.suggested_filename=="openthematic-agreement.csv"
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=report]").click()
        page.once("dialog",lambda d:d.accept())
        with page.expect_download() as pdl:
            page.get_by_role("button",name="Export provenance CSV").click()
        assert pdl.value.suggested_filename=="openthematic-provenance.csv"
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=matrix]").click()
        page.get_by_label("Columns").select_option("group")
        assert "Interviews" in page.locator(".matrix-table").inner_text()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=specialist]").click()
        page.get_by_label("Search term or phrase").fill("First")
        page.get_by_role("button",name="Search concordance").click()
        assert "1 matches" in page.locator("#workspace").inner_text()
        assert page.locator(".kwic-line mark").inner_text()=="First"
        page.get_by_role("button",name="Calculate lexical statistics").click()
        assert "Valid windows" in page.locator("#workspace").inner_text()
        page.get_by_role("button",name="Compare groups").click()
        assert "Interviews" in page.locator("#workspace").inner_text()
        page.get_by_role("button",name="Open document reader").click()
        assert page.locator(".reader-unit").count()==2
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=overview]").click()
        assert page.get_by_role("link",name="View bibliographic record").is_visible()
        assert page.get_by_role("button",name="Load article exercise").is_visible()
        page.get_by_role("button",name="Load article exercise").click()
        assert page.locator(".segment").count()==94
        assert page.get_by_role("button",name="New code",exact=True).is_visible()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=themes]").click()
        assert page.locator(".theme-graph").count()==1
        assert page.locator(".theme-graph-node").count()>1
        page.get_by_role("button",name="Retrieve theme evidence").click()
        assert page.get_by_role("button",name="Link evidence with selected role").first.is_visible()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=matrix]").click()
        assert page.locator(".matrix-table tbody tr").count()==63
        assert page.locator(".matrix-legend .swatch").count()==5
        assert page.locator(".matrix-cell").count()==1323
        cell=page.locator(".matrix-cell:not([data-level='0'])").first
        count=int(cell.inner_text())
        cell.click()
        assert page.locator(".evidence").count()==count
        page.locator(".evidence").first.get_by_role("button",name="Open in coding").click()
        assert page.locator(".context-panel").count()==3
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#title").fill("Personal working copy")
        page.once("dialog",lambda d:d.accept())
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#demo").click()
        assert "Personal working copy" not in page.locator("#title").input_value()
        assert not errors, errors
        assert all(u.startswith("http://127.0.0.1:8765/") or u.startswith("blob:") or u.startswith("data:font/woff;base64,") for u in requests), requests
        browser.close()
        print("UI smoke: demo, themes, kappa, reports, language, coding, encrypted save/load, no external browser requests — PASS")
finally:
    server.terminate();server.wait()
