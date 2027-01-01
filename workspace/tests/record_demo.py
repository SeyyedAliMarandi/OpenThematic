"""Record a short published-article, English-language walkthrough with no external requests."""
import subprocess, time, pathlib
from playwright.sync_api import sync_playwright
server=subprocess.Popen(["python3","-m","http.server","8766","--bind","127.0.0.1"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--no-sandbox"])
        context=browser.new_context(viewport={"width":1440,"height":900},record_video_dir="demo-recording",record_video_size={"width":1440,"height":900})
        page=context.new_page()
        page.goto("http://127.0.0.1:8766/OpenThematic.html")
        page.locator("#en").click()
        page.once("dialog",lambda d:d.accept())
        page.locator("#demo").click()
        page.wait_for_timeout(2500)
        for view in ["retrieval","themes","analytics","matrix","sources","citations","visuals","agreement","settings"]:
            page.locator(f"nav [data-view={view}]").click()
            page.wait_for_timeout(2100)
        context.close();browser.close()
    files=list(pathlib.Path("demo-recording").glob("*.webm"))
    if len(files)!=1: raise RuntimeError("Demo recording missing or ambiguous")
    files[0].rename("demo-recording/OpenThematic-article-demo.webm")
finally: server.terminate();server.wait()
