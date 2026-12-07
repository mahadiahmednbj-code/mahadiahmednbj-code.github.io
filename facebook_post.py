# Posts one feature or tip to your Facebook Page every day, then adds the website link as a comment.
# It uses Facebook's official Graph API with a Page access token kept in GitHub Secrets.
import json, os, sys, urllib.error, urllib.parse, urllib.request

SITE = "https://mahadiahmednbj-code.github.io/"
API = "https://graph.facebook.com/v25.0/"
PAGE = os.environ.get("FB_PAGE_ID", "").strip()
TOKEN = os.environ.get("FB_PAGE_TOKEN", "").strip()
LANG = os.environ.get("FB_LANG", "bn").strip()          # bn, en or both
DRY = os.environ.get("DRY_RUN", "0") == "1"

def call(path, fields):
    data = urllib.parse.urlencode(dict(fields, access_token=TOKEN)).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(API + path, data=data), timeout=40)
        return json.loads(r.read())
    except urllib.error.HTTPError as e:
        print("Facebook error", e.code, e.read().decode("utf-8", "replace")[:500])
        raise

def link_for(url):
    path, _, frag = url.partition("#")
    utm = "utm_source=facebook&utm_medium=social&utm_campaign=daily_post"
    return SITE + path + ("&" if "?" in path else "?") + utm + ("#" + frag if frag else "")

posts = json.load(open("fb_posts.json", encoding="utf-8"))
try:
    state = json.load(open("fb_state.json"))
except Exception:
    state = {"next": 0}
i = int(state.get("next", 0)) % len(posts)
p = posts[i]
text = p["bn"] if LANG == "bn" else p["en"] if LANG == "en" else p["bn"] + "\n\n" + p["en"]
comment = ("👉 এখানে দেখুন: " if LANG == "bn" else "👉 Try it here: " if LANG == "en" else "👉 Link / লিংক: ") + link_for(p["url"])

if DRY:
    print("DRY RUN (nothing is published)\n--- post %d ---\n%s\n--- first comment ---\n%s" % (i + 1, text, comment))
    sys.exit(0)
if not PAGE or not TOKEN:
    print("FB_PAGE_ID or FB_PAGE_TOKEN is not set in GitHub Secrets, so nothing was posted.")
    sys.exit(0)

post_id = call(PAGE + "/feed", {"message": text})["id"]
print("Posted:", post_id)
state["next"] = i + 1          # move on even if the comment fails, so a post is never repeated
json.dump(state, open("fb_state.json", "w"))
try:
    call(post_id + "/comments", {"message": comment})
    print("Link comment added.")
except Exception:
    print("The post is live but the link comment failed. Check that the token has pages_manage_engagement.")
    sys.exit(1)
