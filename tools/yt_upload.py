import json, os, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = json.load(open(f"{ROOT}/queue.json", encoding="utf-8"))
st = json.load(open(f"{ROOT}/uploaded.json"))
todo = [v for v in q if v["file"] not in st["done"]]
if not todo:
    print("queue empty"); sys.exit(0)
v = todo[0]
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"])
yt = build("youtube", "v3", credentials=creds)
tail = "\n\n👉 আজই শুরু করুন: mydeallive.com\n\n#Shorts #MyDealFreelancing #DigitalSkills #ফ্রিল্যান্সিং"
body = {"snippet": {"title": v["title"][:95], "description": v["desc"] + tail, "categoryId": "27",
        "tags": ["MyDealFreelancing", "DigitalSkills", "Shorts", "ফ্রিল্যান্সিং"]},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(f"{ROOT}/{v['file']}", chunksize=-1, resumable=True))
r = req.execute()
print("uploaded", v["file"], r["id"])
st["done"].append(v["file"]); json.dump(st, open(f"{ROOT}/uploaded.json", "w"))
