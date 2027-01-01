"""Tests use synthetic documents and mocked external providers; no network calls."""
import io, json, os, sys, unittest, threading, urllib.request, urllib.error
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import local_server as ls
class LocalTest(unittest.TestCase):
    def test_docx(self):
        from docx import Document
        d=Document();d.add_paragraph("Fictional source text");b=io.BytesIO();d.save(b)
        self.assertEqual(ls.extract_document(b.getvalue(),"docx"),[{"ref":"¶ 1","text":"Fictional source text"}])
    def test_xlsx(self):
        from openpyxl import Workbook
        w=Workbook();w.active.append(["Fictional","Example"]);b=io.BytesIO();w.save(b)
        self.assertEqual(ls.extract_document(b.getvalue(),"xlsx")[0]["text"],"Fictional | Example")
    def test_pdf(self):
        from pypdf import PdfWriter
        from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
        w=PdfWriter();page=w.add_blank_page(612,792)
        font=DictionaryObject({NameObject("/Type"):NameObject("/Font"),NameObject("/Subtype"):NameObject("/Type1"),NameObject("/BaseFont"):NameObject("/Helvetica")})
        page[NameObject("/Resources")]=DictionaryObject({NameObject("/Font"):DictionaryObject({NameObject("/F1"):w._add_object(font)})})
        stream=DecodedStreamObject();stream.set_data(b"BT /F1 12 Tf 50 700 Td (Synthetic PDF) Tj ET");page[NameObject("/Contents")]=w._add_object(stream)
        b=io.BytesIO();w.write(b)
        self.assertIn("Synthetic PDF",ls.extract_document(b.getvalue(),"pdf")[0]["text"])
    def test_xlsx_limits_do_not_silently_truncate(self):
        from openpyxl import Workbook
        w=Workbook();w.active.cell(5001,1,"Synthetic last row");b=io.BytesIO();w.save(b)
        with self.assertRaisesRegex(ValueError,"split it"): ls.extract_document(b.getvalue(),"xlsx")
    def test_pdf_without_text_is_explicitly_rejected(self):
        from pypdf import PdfWriter
        w=PdfWriter();w.add_blank_page(612,792);b=io.BytesIO();w.write(b)
        with self.assertRaisesRegex(ValueError,"without extractable text"): ls.extract_document(b.getvalue(),"pdf")
    def test_ollama_mock(self):
        data={"provider":"ollama","model":"test-local","text":"Fictional sentence","codes":[]}
        with patch.object(ls,"remote_json",return_value={"message":{"content":json.dumps({"suggestions":[{"name":"Participation","reason":"Fictional example"}]})}}) as req:
            self.assertEqual(ls.ai_suggest(data)[0]["name"],"Participation")
            self.assertEqual(req.call_args.args[0],"http://127.0.0.1:11434/api/chat")
            self.assertTrue(req.call_args.kwargs["local"])
        with self.assertRaises(ValueError): ls.ai_suggest({**data,"model":"test:cloud"})
    def test_cloud_requires_consent_and_key(self):
        data={"provider":"openai","model":"example","text":"Synthetic","codes":[]}
        with patch.dict(os.environ,{"OPENAI_API_KEY":"test-not-a-real-key"}),patch.object(ls,"remote_json") as req:
            with self.assertRaises(ValueError): ls.ai_suggest(data,True)
            req.assert_not_called()
            req.return_value={"output":[{"type":"message","content":[{"type":"output_text","text":'{"suggestions":[{"name":"Example","reason":"Synthetic"}]}'}]}]}
            self.assertEqual(ls.ai_suggest({**data,"cloudConsent":True},True)[0]["name"],"Example")
            self.assertFalse(req.call_args.args[1]["store"])
    def test_article_assist_local_and_cloud_consent(self):
        body={"provider":"ollama","model":"test-local","task":"critique","language":"fa","stage":"Problem","guidance":"Cite sources","text":"Synthetic"}
        with patch.object(ls,"remote_json",return_value={"message":{"content":"Review source."}}) as mock:
            self.assertEqual(ls.article_assist(body),"Review source.")
            self.assertTrue(mock.call_args.kwargs["local"])
        with self.assertRaises(ValueError): ls.article_assist({**body,"provider":"openai"},True)
        with self.assertRaises(ValueError): ls.article_assist({**body,"model":"test:cloud"})
        with self.assertRaises(ValueError): ls.article_assist({**body,"language":"xx"})

    def test_crossref_datacite_mock(self):
        with patch.object(ls,"remote_json",return_value={"message":{"items":[{"title":["Synthetic title"],"DOI":"10.0000/demo","published":{"date-parts":[[2025]]}}]}}):
            self.assertEqual(ls.source_search("crossref","public title")[0]["year"],"2025")
        with patch.object(ls,"remote_json",return_value={"data":[{"attributes":{"titles":[{"title":"Synthetic title"}],"doi":"10.0000/demo","publicationYear":2025}}]}):
            self.assertEqual(ls.source_search("datacite","public title")[0]["provider"],"DataCite")
    def test_google_translation_consent_and_alignment(self):
        data={"texts":["Fictional"],"target":"fa"}
        with patch.dict(os.environ,{"GOOGLE_TRANSLATE_API_KEY":"fake-test-key"}),patch.object(ls,"remote_json") as req:
            with self.assertRaises(ValueError): ls.translate_google(data,True)
            req.assert_not_called()
            req.return_value={"data":{"translations":[{"translatedText":"متن ساختگی &amp; مثال"}]}}
            self.assertEqual(ls.translate_google({**data,"consent":True},True),["متن ساختگی & مثال"])
            self.assertEqual(req.call_args.args[1]["format"],"text")
    def test_image_generation_consent_and_png_validation(self):
        import base64
        body={"prompt":"Fictional illustration","model":"gpt-image-2.5-flare"}
        with patch.dict(os.environ,{"OPENAI_API_KEY":"fake-test-key"}),patch.object(ls,"remote_json") as req:
            with self.assertRaises(ValueError): ls.image_generate(body,True)
            req.assert_not_called()
            png=base64.b64encode(b"\x89PNG\r\n\x1a\nsynthetic-fixture").decode()
            req.return_value={"data":[{"b64_json":png}]}
            self.assertEqual(ls.image_generate({**body,"consent":True},True)["mime"],"image/png")
    def test_chart_suggestion_sends_only_numbers(self):
        body={"provider":"ollama","model":"test-local","counts":{"frequency":[1,2],"coverage":[2,1],"private":["Do not send"]}}
        with patch.object(ls,"remote_json",return_value={"message":{"content":'{"dataset":"coverage","chart":"bar","title":"Coverage"}'}}) as req:
            self.assertEqual(ls.chart_suggest(body)["chart"],"bar")
            self.assertNotIn("Do not send",json.dumps(req.call_args.args[1]))
    def test_native_reports_safe_literals(self):
        import base64
        from docx import Document
        from openpyxl import load_workbook
        body={"title":"Fictional","heads":["Source","Text"],"rows":[["Example","=1+1"],["Synthetic","متن ساختگی"]],"rtl":True}
        with patch.object(ls,"remote_json") as req:
            d=Document(io.BytesIO(base64.b64decode(ls.native_report(body,"docx")["content"])))
            self.assertEqual(d.tables[0].cell(2,1).text,"متن ساختگی")
            w=load_workbook(io.BytesIO(base64.b64decode(ls.native_report(body,"xlsx")["content"])))
            self.assertEqual(w.active["B2"].value,"=1+1"); self.assertEqual(w.active["B2"].data_type,"s")
            self.assertTrue(w.active.sheet_view.rightToLeft);req.assert_not_called();w.close()
    def test_native_report_rejects_long_cells(self):
        with self.assertRaises(ValueError): ls.native_report({"title":"Fictional","heads":["Text"],"rows":[["x"*32768]]},"xlsx")
    def test_docx_preserves_heading_and_table_order(self):
        from docx import Document
        d=Document();d.add_heading("Section A",level=1);d.add_paragraph("Before");t=d.add_table(rows=1,cols=1);t.cell(0,0).text="Table cell";d.add_paragraph("After")
        buf=io.BytesIO();d.save(buf);parts=ls.extract_document(buf.getvalue(),"docx")
        self.assertEqual([x["text"] for x in parts],["Section A","Before","Table cell","After"])
        self.assertTrue(all("Section A" in x["ref"] for x in parts))
    def test_drive_oauth_scope_state_and_upload_consent(self):
        from urllib.parse import urlparse,parse_qs
        import base64
        drive=ls.DriveSession(True,"synthetic-id","synthetic-secret")
        q=parse_qs(urlparse(drive.start(8765)["url"]).query)
        self.assertEqual(q["redirect_uri"],["http://127.0.0.1:8765/oauth/google/callback"])
        self.assertEqual(q["code_challenge_method"],["S256"])
        self.assertIn("drive.file",q["scope"][0]);self.assertNotIn("https://www.googleapis.com/auth/drive ",q["scope"][0])
        with self.assertRaises(ValueError):drive.finish("wrong","code")
        with self.assertRaises(ValueError):drive.upload({"name":"test.txt","content":base64.b64encode(b"example").decode(),"consent":True})
        drive.clear();self.assertFalse(drive.status()["connected"])
    def test_drive_mock_provider_roundtrip(self):
        from urllib.parse import urlparse,parse_qs
        import base64
        drive=ls.DriveSession(True,"synthetic-id","synthetic-secret")
        state=parse_qs(urlparse(drive.start(8765)["url"]).query)["state"][0]
        module=__import__(drive.__class__.__module__,fromlist=["request"])
        replies=[{"access_token":"test-access","scope":"openid email https://www.googleapis.com/auth/drive.file","expires_in":3600},{"email":"sample@example.invalid","email_verified":True},{"id":"fixture","name":"example.txt"}]
        with patch.object(module,"request",side_effect=[json.dumps(x).encode() for x in replies]) as mock:
            drive.finish(state,"test-code")
            self.assertTrue(drive.status()["connected"])
            self.assertNotIn("access_token",drive.status())
            self.assertEqual(drive.upload({"name":"example.txt","content":base64.b64encode(b"example").decode(),"consent":True,"plaintextConsent":True})["id"],"fixture")
            self.assertIn(b"code_verifier=",mock.call_args_list[0].args[1])
            self.assertIn(b"example",mock.call_args_list[2].args[1])
        drive.clear();self.assertFalse(drive.status()["connected"])
    def test_drive_encrypted_workspace_requires_matching_envelope(self):
        import base64
        drive=ls.DriveSession(True,"synthetic-id","synthetic-secret")
        module=__import__(drive.__class__.__module__,fromlist=["request"])
        pack=lambda payload:base64.b64encode(json.dumps(payload).encode()).decode()
        with patch.object(drive,"bearer",return_value="test-access"),patch.object(module,"request",return_value=b'{"id":"fixture","name":"projects.otw"}') as req:
            with self.assertRaises(ValueError):drive.upload({"name":"projects.otw","content":pack({"format":"openthematic-workspace-v1","projects":[]}),"consent":True,"plaintextConsent":True})
            with self.assertRaises(ValueError):drive.upload({"name":"projects.otw","content":pack({"format":"openthematic-encrypted-v1","ciphertext":"fake"}),"consent":True})
            req.assert_not_called()
            self.assertEqual(drive.upload({"name":"projects.otw","content":pack({"format":"openthematic-workspace-encrypted-v1","ciphertext":"synthetic"}),"consent":True})["id"],"fixture")
    def test_drive_no_auth_without_configuration(self):
        drive=ls.DriveSession(False,"id","secret")
        self.assertFalse(drive.status()["configured"])
        with self.assertRaises(ValueError):drive.start(8765)
    def test_bridge_origin_and_token(self):
        srv=ls.ThreadingHTTPServer(("127.0.0.1",0),ls.Handler);srv.token="test-secret";srv.allow_cloud=False
        thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
        base=f"http://127.0.0.1:{srv.server_port}"
        try:
            self.assertEqual(json.load(urllib.request.urlopen(base+"/api/status"))["token"],"test-secret")
            req=urllib.request.Request(base+"/api/ai",data=b"{}",headers={"Origin":"https://example.com","X-OT-Token":"test-secret"})
            with self.assertRaises(urllib.error.HTTPError) as e: urllib.request.urlopen(req)
            self.assertEqual(e.exception.code,403)
            req=urllib.request.Request(base+"/api/ai",data=b"{}",headers={"Origin":base,"X-OT-Token":"wrong"})
            with self.assertRaises(urllib.error.HTTPError) as e: urllib.request.urlopen(req)
            self.assertEqual(e.exception.code,403)
        finally: srv.shutdown();srv.server_close();thread.join()
if __name__=="__main__": unittest.main()
