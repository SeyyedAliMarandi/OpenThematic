"""Optional per-process Google OAuth desktop session and Drive file-scope storage.
No account database, token persistence, full-Drive permission or automatic upload.
"""
import base64, hashlib, json, os, re, secrets, threading, time
from urllib.parse import urlencode, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

SCOPE="openid email https://www.googleapis.com/auth/drive.file"
LIMIT=12*1024*1024
MIMES={"otx":"application/octet-stream","otw":"application/octet-stream","txt":"text/plain","md":"text/markdown","csv":"text/csv","ris":"application/x-research-info-systems","json":"application/json","pdf":"application/pdf","docx":"application/vnd.openxmlformats-officedocument.wordprocessingml.document","xlsx":"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
def request(url, data=None, token=None, content_type=None, limit=LIMIT):
    headers={"Accept":"application/json","User-Agent":"OpenThematic"}
    if token: headers["Authorization"]="Bearer "+token
    if content_type: headers["Content-Type"]=content_type
    try:
        with build_opener(NoRedirect()).open(Request(url,data=data,headers=headers),timeout=45) as res:
            raw=res.read(limit+1)
            if len(raw)>limit: raise ValueError("Google response exceeds size limit")
            return raw
    except HTTPError as e: raise ValueError(f"Google returned HTTP {e.code}") from None
    except (OSError, TimeoutError): raise ValueError("Google provider unavailable") from None

def filename(name):
    if not isinstance(name,str) or not re.fullmatch(r"[^/\\\x00-\x1f]{1,160}",name) or "." not in name:
        raise ValueError("Invalid filename")
    ext=name.rsplit(".",1)[-1].lower()
    if ext not in MIMES: raise ValueError("Unsupported file type")
    return name,ext

class DriveSession:
    def __init__(self,enabled=False,client_id=None,client_secret=None):
        self.client_id=client_id or os.getenv("GOOGLE_OAUTH_CLIENT_ID","")
        self.client_secret=client_secret or os.getenv("GOOGLE_OAUTH_CLIENT_SECRET","")
        self.enabled=bool(enabled and self.client_id and self.client_secret)
        self.lock=threading.RLock()
        self.pending=None
        self.token=None
        self.expires=0
        self.email=""
    def clear(self):
        with self.lock:
            self.pending=None;self.token=None;self.expires=0;self.email=""
    def status(self):
        with self.lock:
            if self.token and time.monotonic()>=self.expires:self.clear()
            return {"configured":self.enabled,"connected":bool(self.token),"email":self.email if self.token else ""}
    def start(self,port):
        if not self.enabled:raise ValueError("Google Drive is not configured in the local companion")
        with self.lock:
            self.clear()
            state=secrets.token_urlsafe(32);verifier=secrets.token_urlsafe(48)
            redirect=f"http://127.0.0.1:{port}/oauth/google/callback"
            self.pending=(state,verifier,redirect,time.monotonic()+300)
            challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
            return {"url":"https://accounts.google.com/o/oauth2/v2/auth?"+urlencode({"client_id":self.client_id,"redirect_uri":redirect,"response_type":"code","scope":SCOPE,"state":state,"code_challenge":challenge,"code_challenge_method":"S256","prompt":"select_account","access_type":"online"})}
    def finish(self,state,code):
        with self.lock:
            if not self.enabled or not self.pending:raise ValueError("No active authorization")
            expected,verifier,redirect,expiry=self.pending
            if time.monotonic()>expiry or not state or not secrets.compare_digest(expected,state):raise ValueError("Authorization state mismatch or expired")
            self.pending=None
            if not code:raise ValueError("Google authorization was not completed")
            params={"client_id":self.client_id,"client_secret":self.client_secret,"redirect_uri":redirect,"grant_type":"authorization_code","code":code,"code_verifier":verifier}
            tok=json.loads(request("https://oauth2.googleapis.com/token",urlencode(params).encode(),content_type="application/x-www-form-urlencoded",limit=65536))
            access=tok.get("access_token")
            if not isinstance(access,str) or "https://www.googleapis.com/auth/drive.file" not in tok.get("scope","").split():raise ValueError("Google Drive permission not granted")
            info=json.loads(request("https://openidconnect.googleapis.com/v1/userinfo",token=access,limit=65536))
            if info.get("email_verified") is not True:raise ValueError("Verified Google email required")
            self.email=str(info.get("email",""))[:320];self.token=access
            self.expires=time.monotonic()+max(0,min(int(tok.get("expires_in",3600))-30,3600))
    def bearer(self):
        if not self.status()["connected"]:raise ValueError("Connect Google account first")
        return self.token
    def list(self):
        q=urlencode({"q":"trashed = false","pageSize":100,"fields":"nextPageToken,files(id,name,size,mimeType,modifiedTime)","orderBy":"modifiedTime desc"})
        result=json.loads(request("https://www.googleapis.com/drive/v3/files?"+q,token=self.bearer(),limit=1024*1024))
        files=[]
        for f in result.get("files",[]):
            try:filename(f.get("name"));size=int(f.get("size",0))
            except (ValueError,TypeError):continue
            if 0<size<=LIMIT and re.fullmatch(r"[A-Za-z0-9_-]{1,200}",str(f.get("id",""))):
                files.append({k:f.get(k) for k in ("id","name","size","modifiedTime")})
        return {"files":files,"more":bool(result.get("nextPageToken"))}
    def upload(self,body):
        if body.get("consent") is not True:raise ValueError("Explicit upload consent required")
        name,ext=filename(body.get("name"))
        try:raw=base64.b64decode(body.get("content",""),validate=True)
        except Exception:raise ValueError("Invalid file data") from None
        if not raw or len(raw)>LIMIT:raise ValueError("File exceeds 12 MB")
        if ext in ("otx","otw"):
            try:
                payload=json.loads(raw)
                expected={"otx":"openthematic-encrypted-v1","otw":"openthematic-workspace-encrypted-v1"}[ext]
                if payload.get("format")!=expected or not isinstance(payload.get("ciphertext"),str) or not payload["ciphertext"]:raise ValueError("Invalid encrypted backup")
            except Exception:raise ValueError("Encrypted OpenThematic backup required") from None
        elif body.get("plaintextConsent") is not True:raise ValueError("Explicit plaintext consent required")
        boundary="ot-"+secrets.token_hex(16)
        meta=json.dumps({"name":name},ensure_ascii=False).encode()
        rawbody=(f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n".encode()+meta+f"\r\n--{boundary}\r\nContent-Type: {MIMES[ext]}\r\n\r\n".encode()+raw+f"\r\n--{boundary}--\r\n".encode())
        return json.loads(request("https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,name",rawbody,self.bearer(),"multipart/related; boundary="+boundary,limit=65536))
    def download(self,body):
        id=body.get("id")
        if not isinstance(id,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,200}",id):raise ValueError("Invalid file ID")
        token=self.bearer()
        meta=json.loads(request(f"https://www.googleapis.com/drive/v3/files/{quote(id)}?fields=name,size",token=token,limit=65536))
        name,_=filename(meta.get("name"))
        if int(meta.get("size",0))>LIMIT:raise ValueError("File exceeds limit")
        raw=request(f"https://www.googleapis.com/drive/v3/files/{quote(id)}?alt=media",token=token)
        return {"name":name,"content":base64.b64encode(raw).decode()}
