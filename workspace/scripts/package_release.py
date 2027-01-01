"""Build a reproducible portable source bundle from an explicit application allowlist."""
import hashlib, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dist"
FILES=["OpenThematic.html","index.html","README.md","README.fa.md","LICENSE","CHANGELOG.md","CITATION.cff","CONTRIBUTING.md","SECURITY.md","package.json","requirements.txt","assets/logo.svg","assets/interface-font.css","assets/FONT-LICENSE.txt","src/core.js","src/article.js","src/article-ui.js","tests/article.test.js","tests/article_smoke.py","docs/ARTICLE-WORKSPACE.md","src/article-sample.js","docs/ARTICLE-SAMPLE.md","src/app.js","src/style.css","scripts/local_server.py","scripts/google_drive.py","docs/GOOGLE-DRIVE.md","scripts/build_single.py","scripts/package_release.py","docs/INSTALL.md","docs/INTEGRATIONS.md","docs/QUICKSTART.md","docs/REVIEWER.md","docs/VALIDATION.md","docs/ROADMAP.md","docs/MAINTENANCE.md","docs/SOFTWARE-NOTE.md","docs/LAUNCH.md","docs/COMPARISON.md","docs/RELEASE-CHECKLIST.md","tests/core.test.js","tests/advanced.test.js","tests/article-sample.test.js","tests/release-hardening.test.js","tests/specialist.test.js","tests/specialist-ui.test.js","docs/PERSIAN-ARABIC-LAB.md","tests/test_local_server.py","tests/smoke.py","tests/record_demo.py"]
version=json.loads((ROOT/"package.json").read_text())["version"]
OUT.mkdir(exist_ok=True)
archive=OUT/f"OpenThematic-v{version}.zip"
with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in sorted(FILES):
        p=ROOT/name
        if p.is_symlink() or not p.is_file(): raise ValueError(f"Missing or symlinked public file: {name}")
        info=zipfile.ZipInfo(f"OpenThematic-v{version}/{name}",(1980,1,1,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16
        z.writestr(info,p.read_bytes())
(OUT/"SHA256SUMS.txt").write_text(hashlib.sha256(archive.read_bytes()).hexdigest()+"  "+archive.name+"\n")
print(archive.name,"contains",len(FILES),"explicit public files")
