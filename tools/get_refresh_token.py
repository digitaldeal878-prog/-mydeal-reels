# Run once on your own computer: pip install google-auth-oauthlib ; python get_refresh_token.py client_secret.json
import sys
from google_auth_oauthlib.flow import InstalledAppFlow
f = InstalledAppFlow.from_client_secrets_file(sys.argv[1], ["https://www.googleapis.com/auth/youtube.upload"])
c = f.run_local_server(port=0, access_type="offline", prompt="consent")
print("REFRESH TOKEN:", c.refresh_token)
