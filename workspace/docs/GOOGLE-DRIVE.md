# Optional Google account and Drive connection

This is **not** an independent hosted account system. The GitHub Pages build is static and cannot securely store server-side account credentials. OpenThematic's local companion supports an actual Google account session and access to app-authorized Drive files through OAuth.

1. In your own Google Cloud project, enable the Google Drive API, configure the OAuth consent screen and create an OAuth client of type **Desktop app**. Add your own account as a test user if required. Official setup: https://developers.google.com/identity/protocols/oauth2/native-app
2. Set the downloaded Desktop client's ID and secret locally (use your shell's environment configuration; do not share them or commit them to GitHub):
   - `GOOGLE_OAUTH_CLIENT_ID`
   - `GOOGLE_OAUTH_CLIENT_SECRET`
3. Install local dependencies from requirements.txt and run: `python scripts/local_server.py --enable-google-drive`. Open the **local** URL printed by the server, not GitHub Pages.
4. Open Account & cloud → Sign in / connect with Google → Continue to Google. Choose your account, authorize only the requested permissions, return to OpenThematic, and refresh status.
5. Upload a selected document or save an encrypted project backup or upload a previously saved encrypted workspace (.otw), then download or import app-authorized files from the displayed list. Files larger than 12 MB are not supported. The Drive file scope does not enumerate every pre-existing file in your Drive. The application does not create public share links.
6. Disconnect when finished. Tokens and OAuth state live only in the companion process's memory, and expire. Disconnect removes local state; to revoke Google authorization itself, use your Google account permissions.

The authorization uses PKCE and a temporary loopback callback. Explicit confirmation is required for every upload. Project backups are encrypted in the browser before sending, and the passphrase is never sent. Ordinary selected documents are not encrypted; use this only for materials you have permission to send to Google. Avoid private research texts unless you explicitly accept that storage risk.

Live Google OAuth requires real operator configuration, and has not been tested with production credentials. Mock tests do not establish Google consent-screen approval or account availability. Independent hosted account registration, password reset and multi-user sync require a separate managed authentication/storage backend and security review.
