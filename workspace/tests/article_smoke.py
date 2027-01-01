"""Browser end-to-end for new article workspace. Uses synthetic text and published exercise only."""
import pathlib, subprocess, tempfile, os
from playwright.sync_api import sync_playwright
from docx import Document
server=subprocess.Popen(["python3","-m","http.server","8767","--bind","127.0.0.1"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(**({"executable_path":os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}),args=["--no-sandbox"])
        page=browser.new_page(accept_downloads=True)
        errors=[];page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto("http://127.0.0.1:8767")
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=article]").click()
        assert "پژوهش جدید" in page.locator("#article-field").input_value()
        assert page.locator(".article-step").count()==32
        page.locator("#article-field").fill("عنوان پژوهش آزمایشی")
        page.get_by_role("button",name="تأیید و مرحله بعد").click()
        page.locator("#article-field").fill("مسئله آزمایشی")
        page.get_by_role("button",name="تأیید و مرحله بعد").click()
        assert "ضرورت" in page.locator(".article-step-heading h3").inner_text()
        page.locator(".article-banner select").select_option("ar")
        assert "الأهمية" in page.locator(".article-step-heading h3").inner_text()
        assert page.locator(".article-studio").get_attribute("dir")=="rtl"
        page.locator(".article-banner select").select_option("en")
        assert page.locator(".article-studio").get_attribute("dir")=="ltr"
        page.get_by_role("button",name="Preview & export").click()
        assert "عنوان پژوهش آزمایشی" in page.locator(".article-paper").inner_text()
        page.locator(".article-export-options select").first.select_option("imrad")
        page.on("dialog",lambda dialog:dialog.accept())
        with page.expect_download() as dl:
            page.get_by_role("button",name="Word (.docx)",exact=True).click()
        with tempfile.TemporaryDirectory() as tmp:
            f=pathlib.Path(tmp)/"manuscript.docx";dl.value.save_as(f)
            assert "عنوان پژوهش آزمایشی" in Document(f).paragraphs[0].text
        # Public example is independent and imported only on explicit request.
        if page.locator("#project-switch").is_hidden(): page.locator("#project-menu").click()
        page.locator("#demo").click()
        page.locator("#mobile-nav").click()
        page.locator("nav [data-view=article]").click()
        assert "تمرین آموزشی" in page.locator(".article-main").inner_text()
        page.get_by_role("button",name="پیش‌نمایش و خروجی مقاله").click()
        assert "مرندی" in page.locator(".article-paper").inner_text()
        page.get_by_text("افزودن پیوست شواهد کامل کدگذار الف",exact=True).click()
        tables=page.locator(".article-paper table")
        assert tables.count()==3
        assert [tables.nth(i).locator("tbody tr").count() for i in range(3)]==[94,104,63]
        with page.expect_download() as dl:
            page.get_by_role("button",name="Word (.docx)",exact=True).click()
        with tempfile.TemporaryDirectory() as tmp:
            f=pathlib.Path(tmp)/"sample.docx";dl.value.save_as(f)
            assert [len(t.rows)-1 for t in Document(f).tables]==[94,104,63]
        assert not errors,errors
        browser.close()
        print("Article browser smoke passed")
finally:
    server.terminate();server.wait()
