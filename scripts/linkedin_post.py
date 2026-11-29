#!/usr/bin/env python3
"""
linkedin_post.py: publish one LinkedIn feed post draft from distribution/.

A command run by hand, never by a workflow. It reads the post text, the image
and the alt text out of a draft file and sends them through LinkedIn's API, so
nothing is pasted and the empty lines between paragraphs survive. A dry run is
the default: nothing reaches LinkedIn without --publish.

  python3 scripts/linkedin_post.py auth
  python3 scripts/linkedin_post.py status
  python3 scripts/linkedin_post.py post distribution/<draft>.md             dry run
  python3 scripts/linkedin_post.py post distribution/<draft>.md --publish   posts it

API: the pair the self-serve "Share on LinkedIn" product documents, which is
POST /v2/ugcPosts with the image registered through
/v2/assets?action=registerUpload. The author is urn:li:person:<sub>, where sub
comes from /v2/userinfo ("Sign In with LinkedIn using OpenID Connect").
Docs read on 29 November 2026:
  learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/share-on-linkedin
  learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/sign-in-with-linkedin-v2
  learn.microsoft.com/en-us/linkedin/shared/authentication/authorization-code-flow

Credentials live in the macOS Keychain under the service name below and are
never written to a file or printed.
  client-id, client-secret   stored once by hand (scripts/README.md), or the
                             environment variables LINKEDIN_CLIENT_ID and
                             LINKEDIN_CLIENT_SECRET
  access-token, token-expires-at, member-id   written by `auth`

Env
  DRY_RUN=1   never publish, even with --publish
"""
import argparse, datetime as dt, hmac, json, os, re, secrets, subprocess, sys, time
import urllib.error, urllib.parse, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVICE = "agent-365-guide-linkedin"
ENV = {"client-id": "LINKEDIN_CLIENT_ID", "client-secret": "LINKEDIN_CLIENT_SECRET"}
REDIRECT_PORT = 8765
REDIRECT_URI = f"http://localhost:{REDIRECT_PORT}/callback"
SCOPES = "openid profile w_member_social"
AUTHORISE_URL = "https://www.linkedin.com/oauth/v2/authorization"
TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"
USERINFO_URL = "https://api.linkedin.com/v2/userinfo"
REGISTER_URL = "https://api.linkedin.com/v2/assets?action=registerUpload"
POSTS_URL = "https://api.linkedin.com/v2/ugcPosts"
POST_LINK = "https://www.linkedin.com/feed/update/"
LIMIT = 1300
IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".gif")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
ME = "python3 scripts/linkedin_post.py"
UA = "agent-365-guide-linkedin-post/1.0"


class Stop(Exception):
    """A plain message for the person at the keyboard; no traceback."""


class Unreachable(Stop):
    """The request may or may not have arrived."""


# ---------- HTTP: the only code that touches the network ----------
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):  # a redirect would carry the token to another address
        return None


def http(method, url, headers=None, data=None, timeout=60):
    """One request, no retries, no redirects. Returns (status, headers, body).
    The tests replace this function, so nothing else may open a connection."""
    u = urllib.parse.urlsplit(url)
    host = u.hostname or ""
    if u.scheme != "https" or not (host == "linkedin.com" or host.endswith(".linkedin.com")):
        raise Stop(f"Refusing to send anything to {u.scheme}://{host}: not an https LinkedIn address.")
    req = urllib.request.Request(url, data=data, method=method, headers={"User-Agent": UA, **(headers or {})})
    try:
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=timeout) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()
    except (urllib.error.URLError, OSError) as e:
        raise Unreachable(f"Could not reach {host}: {getattr(e, 'reason', e)}")


def said(status, body, *hide):
    """LinkedIn's answer in one line, with anything secret taken out."""
    text = " ".join(body.decode("utf-8", "replace").split())[:300]
    for s in hide:
        if s:
            text = text.replace(s, "[hidden]")
    return f"HTTP {status}" + (f": {text}" if text else "")


def api(method, url, token, payload=None):
    headers = {"Authorization": f"Bearer {token}", "X-Restli-Protocol-Version": "2.0.0"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    status, h, body = http(method, url, headers, data)
    if status == 401:
        raise Stop(f"LinkedIn rejected the stored token ({said(status, body, token)}). Run: {ME} auth")
    return status, h, body


# ---------- Keychain ----------
def keychain_get(account):
    env = ENV.get(account)
    if env and os.environ.get(env):
        return os.environ[env]
    try:
        r = subprocess.run(["security", "find-generic-password", "-s", SERVICE, "-a", account, "-w"],
                           capture_output=True, text=True)
    except OSError:
        return None  # no `security` command: not a Mac
    value = r.stdout.rstrip("\n")
    return value if r.returncode == 0 and value else None


def keychain_set(account, value):
    """Store through `security -i`, which reads the command from standard input,
    so the value never appears in a process list or in shell history."""
    if not re.fullmatch(r"[A-Za-z0-9._~+/=-]+", value):
        raise Stop(f"Not stored: the {account} LinkedIn returned has characters this script does not expect.")
    line = f'add-generic-password -U -s {SERVICE} -a {account} -l "LinkedIn posting, {account}" -w "{value}"\n'
    try:
        subprocess.run(["security", "-i"], input=line, capture_output=True, text=True)
    except OSError:
        raise Stop("The `security` command is missing. This script keeps its token in the macOS Keychain.")
    if keychain_get(account) != value:
        raise Stop(f"Could not store the {account} in the Keychain. Is the login keychain unlocked?")


def token_state(now=None):
    """('absent' | 'expired' | 'ok', whole days left, expiry date)."""
    now = time.time() if now is None else now
    token, expires = keychain_get("access-token"), keychain_get("token-expires-at")
    if not token:
        return "absent", 0, None
    try:
        expires = int(expires)
    except (TypeError, ValueError):
        return "expired", 0, None  # a token with no expiry on record is not trusted
    day = dt.date.fromtimestamp(expires)
    if expires <= now:
        return "expired", 0, day
    return "ok", int((expires - now) // 86400), day


def long_date(d):
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


# ---------- auth ----------
def authorisation_url(client_id, state):
    return AUTHORISE_URL + "?" + urllib.parse.urlencode(
        {"response_type": "code", "client_id": client_id, "redirect_uri": REDIRECT_URI,
         "state": state, "scope": SCOPES}, quote_via=urllib.parse.quote)


def wait_for_code(state, port=REDIRECT_PORT, timeout=300, on_ready=None):
    """Listen on localhost for LinkedIn's redirect and return the authorisation
    code. The request line carries the code, so nothing is logged."""
    got = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            u = urllib.parse.urlsplit(self.path)
            if u.path != "/callback":
                self.send_error(404); return
            got.update({k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()})
            page = ("<!doctype html><meta charset=utf-8><title>LinkedIn posting</title>"
                    "<p style='font:16px system-ui;margin:3em'>Done. Close this tab and go back to the terminal.</p>")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(page.encode("utf-8"))

        def log_message(self, *a):
            pass

    try:
        server = HTTPServer(("127.0.0.1", port), Handler)
    except OSError as e:
        raise Stop(f"Could not listen on localhost port {port} ({e.strerror or e}). Close whatever is using it and run auth again.")
    try:
        server.timeout = 1
        if on_ready:
            on_ready(server.server_address[1])
        deadline = time.time() + timeout
        while not got and time.time() < deadline:
            server.handle_request()
    finally:
        server.server_close()
    if not got:
        raise Stop("No answer from LinkedIn within five minutes. Nothing was stored; run auth again.")
    if not hmac.compare_digest(got.get("state", ""), state):
        raise Stop("The answer did not carry this run's state value, so it was ignored. Nothing was stored; run auth again.")
    if "error" in got:
        raise Stop(f"LinkedIn did not authorise the app: {got['error']}. {got.get('error_description', '')}".strip())
    if not got.get("code"):
        raise Stop("LinkedIn's answer had no authorisation code. Nothing was stored; run auth again.")
    return got["code"]


def exchange_code(code, client_id, client_secret):
    form = urllib.parse.urlencode({"grant_type": "authorization_code", "code": code, "client_id": client_id,
                                   "client_secret": client_secret, "redirect_uri": REDIRECT_URI}).encode()
    status, _, body = http("POST", TOKEN_URL, {"Content-Type": "application/x-www-form-urlencoded"}, form)
    try:
        d = json.loads(body.decode("utf-8")) if status == 200 else {}
        token, seconds = d["access_token"], int(d["expires_in"])
    except (ValueError, KeyError, TypeError):
        raise Stop(f"LinkedIn did not issue a token ({said(status, body, code, client_secret)}). "
                   f"Check the client id, the client secret and that the app's redirect URL is exactly {REDIRECT_URI}")
    return token, seconds


def fetch_member_id(token):
    status, _, body = api("GET", USERINFO_URL, token)
    try:
        return json.loads(body.decode("utf-8"))["sub"] if status == 200 else None
    except (ValueError, KeyError, TypeError):
        return None


def cmd_auth(args):
    client_id, client_secret = keychain_get("client-id"), keychain_get("client-secret")
    if not (client_id and client_secret):
        raise Stop("No LinkedIn client id and secret found. Store them once, as scripts/README.md describes:\n"
                   f"  security add-generic-password -U -s {SERVICE} -a client-id -w\n"
                   f"  security add-generic-password -U -s {SERVICE} -a client-secret -w")
    state = secrets.token_urlsafe(24)
    url = authorisation_url(client_id, state)

    def open_browser(_port):
        print("Opening LinkedIn in your browser. Sign in there and choose Allow.")
        print(f"If no page opens, paste this address into a browser:\n  {url}\n")
        webbrowser.open(url)

    code = wait_for_code(state, on_ready=open_browser)
    token, seconds = exchange_code(code, client_id, client_secret)
    member = fetch_member_id(token)
    if not member:
        raise Stop("LinkedIn issued a token but would not say who you are, so nothing was stored. "
                   "Check the app has the product \"Sign In with LinkedIn using OpenID Connect\".")
    expires = int(time.time()) + seconds
    keychain_set("access-token", token)
    keychain_set("token-expires-at", str(expires))
    keychain_set("member-id", member)
    print(f"Authorised. The token is in the Keychain and lasts {seconds // 86400} days, "
          f"until {long_date(dt.date.fromtimestamp(expires))}.")
    print("LinkedIn gives a self-serve app no refresh token, so run auth again before then.")
    return 0


# ---------- status ----------
def cmd_status(args):
    have_client = bool(keychain_get("client-id") and keychain_get("client-secret"))
    print("Client id and secret: " + ("found." if have_client else "not found. See scripts/README.md, LinkedIn posting."))
    state, days, day = token_state()
    if state == "absent":
        print(f"Token: none stored. Run: {ME} auth")
    elif state == "expired":
        print("Token: expired" + (f" on {long_date(day)}" if day else "") + f". Run: {ME} auth")
    else:
        print(f"Token: stored, {days} day{'' if days == 1 else 's'} left (expires {long_date(day)}).")
        if days <= 7:
            print(f"Re-authorise soon: {ME} auth")
    return 0


# ---------- the draft ----------
def parse_draft(md):
    """The post text, image path and alt text from a feed post draft
    (distribution/README.md). The text is what sits under '## Body' between two
    '---' rules. Paragraphs are separated by empty lines in the file and by
    exactly one empty line in the post; a paragraph wrapped over several lines
    is joined with spaces, as Markdown would."""
    lines = md.splitlines()
    body_at = next((n for n, l in enumerate(lines) if l.strip() == "## Body"), None)
    if body_at is None:
        raise Stop("No '## Body' heading in this file. Is it a feed post draft?")
    above = [l.strip() for l in lines[:body_at] if l.strip()]
    end = next((n for n in range(body_at + 1, len(lines)) if lines[n].strip() == "---"), None)
    if not above or above[-1] != "---" or end is None:
        raise Stop("The body must sit between two '---' rules, one above '## Body' and one below the text.")
    paragraphs, current = [], []
    for l in lines[body_at + 1:end] + [""]:
        if l.strip():
            current.append(l.strip())
        elif current:
            paragraphs.append(" ".join(current)); current = []
    steps = "\n".join(lines[:body_at])
    image = re.search(r"`([^`\n]+\.(?:png|jpe?g|gif))`", steps, re.I)
    alt = re.search(r'Alt text[^:"\n]*:\s*"(.+?)"[ \t]*(?:\n[ \t]*\n|\n[ \t]*\d+\.[ \t]|\Z)', steps, re.S)
    return {"text": "\n\n".join(paragraphs), "paragraphs": len(paragraphs),
            "image": image.group(1) if image else None,
            "alt": " ".join(alt.group(1).split()) if alt else None,
            "posted": bool(re.search(r"\*\*Status: posted", md[:600])),
            "has_status": bool(re.search(r"\*\*Status:[^*]*\*\*", md))}


def image_file(rel):
    """A draft names its image; only an image inside this repository is ever uploaded."""
    path = os.path.realpath(rel if os.path.isabs(rel) else os.path.join(ROOT, rel))
    inside = os.path.commonpath([path, os.path.realpath(ROOT)]) == os.path.realpath(ROOT)
    return path if inside and path.lower().endswith(IMAGE_TYPES) and os.path.isfile(path) else None


def mark_posted(md, day, link):
    """The draft with its status line and Posted line filled in. The status must
    start '**Status: posted' because feedback_collect.last_posted() looks for that."""
    md, n = re.subn(r"\*\*Status:[^*]*\*\*", f"**Status: posted, {long_date(day)}.**", md, count=1)
    if not n:
        raise Stop("No '**Status: ...**' line to mark as posted.")
    posted = f"Posted: {long_date(day)}, {link}" if link else f"Posted: {long_date(day)}. LinkedIn returned no post id; add the link by hand."
    md, n = re.subn(r"(?m)^Posted:[ \t]*$", posted, md, count=1)
    if not n:  # no empty Posted line: put one under the status paragraph
        at = md.index("**Status: posted")
        gap = md.find("\n\n", at)
        gap = len(md.rstrip("\n")) if gap < 0 else gap
        md = md[:gap] + "\n\n" + posted + md[gap:]
    return md


def problems(draft, path, with_token=True):
    out = []
    if draft["posted"]:
        out.append("this file is already marked posted.")
    elif not draft["has_status"]:
        out.append("the file has no '**Status: ...**' line, so it could not be marked posted afterwards.")
    if not draft["text"]:
        out.append("the body is empty.")
    if len(draft["text"]) > LIMIT:
        out.append(f"the body is {len(draft['text']):,} characters; the limit is {LIMIT:,}.")
    if not draft["image"]:
        out.append("the steps above the body name no image file.")
    elif not image_file(draft["image"]):
        out.append(f"the image {draft['image']} is missing, or is not a PNG, JPG or GIF inside this repository.")
    if not os.access(path, os.W_OK):
        out.append("the draft file is not writable, so it could not be marked posted afterwards.")
    if with_token:
        state, _, day = token_state()
        if state == "absent":
            out.append(f"no LinkedIn token is stored. Run: {ME} auth")
        elif state == "expired":
            out.append("the LinkedIn token expired" + (f" on {long_date(day)}" if day else "") + f". Run: {ME} auth")
    return out


def describe(draft, path):
    img = image_file(draft["image"]) if draft["image"] else None
    state, days, day = token_state()
    token = {"absent": f"none stored; run `{ME} auth` before --publish",
             "expired": f"expired; run `{ME} auth` before --publish"}.get(state) or f"stored, {days} days left"
    rule = "=" * 72
    rows = [("Draft", os.path.relpath(path, ROOT)),
            ("Status", "already marked posted" if draft["posted"] else "draft"),
            ("Sent as", "the authenticated member, visibility PUBLIC"),
            ("Sent to", f"POST {POSTS_URL}"),
            ("Characters", f"{len(draft['text']):,} of {LIMIT:,}"),
            ("Paragraphs", f"{draft['paragraphs']}, one empty line between each"),
            ("Image", f"{draft['image']} ({os.path.getsize(img):,} bytes)" if img else f"{draft['image'] or 'none named'} (NOT FOUND)"),
            ("Alt text", f"{len(draft['alt'])} characters, below" if draft["alt"] else "none found in the draft; the image would go out without it"),
            ("Token", token)]
    out = [f"{k + ':':<12} {v}" for k, v in rows]
    if draft["alt"]:
        out += ["", "Alt text:", draft["alt"]]
    out += ["", "Text, between the two rules, exactly as it would be sent:", rule, draft["text"], rule]
    return "\n".join(out)


def publish(draft, token, member):
    """Three calls, in order, none retried. Returns the post URN (or None if
    LinkedIn created the post without naming it)."""
    author = f"urn:li:person:{member}"
    with open(image_file(draft["image"]), "rb") as f:
        image = f.read()
    try:
        status, _, body = api("POST", REGISTER_URL, token, {"registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"], "owner": author,
            "serviceRelationships": [{"relationshipType": "OWNER", "identifier": "urn:li:userGeneratedContent"}]}})
        try:
            value = json.loads(body.decode("utf-8"))["value"] if status == 200 else {}
            asset = value["asset"]
            upload = value["uploadMechanism"]["com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"]["uploadUrl"]
        except (ValueError, KeyError, TypeError):
            raise Stop(f"LinkedIn would not accept an image upload ({said(status, body, token)}).")
        status, _, body = http("PUT", upload, {"Authorization": f"Bearer {token}", "Content-Type": "application/octet-stream"}, image)
        if status not in (200, 201):
            raise Stop(f"The image upload failed ({said(status, body, token)}).")
    except Stop as e:  # the post itself has not been attempted yet
        raise Stop(f"{e} Nothing was published.")
    media = {"status": "READY", "media": asset}
    if draft["alt"]:
        media["description"] = {"text": draft["alt"]}
    payload = {"author": author, "lifecycleState": "PUBLISHED",
               "specificContent": {"com.linkedin.ugc.ShareContent": {
                   "shareCommentary": {"text": draft["text"]}, "shareMediaCategory": "IMAGE", "media": [media]}},
               "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}}
    unsure = "It is not certain whether the post went out. Look at your LinkedIn profile before running this again, or it may be posted twice."
    try:
        status, headers, body = api("POST", POSTS_URL, token, payload)
    except Unreachable as e:
        raise Stop(f"{e}\n{unsure}")
    if status != 201:
        if 400 <= status < 500:
            raise Stop(f"LinkedIn refused the post ({said(status, body, token)}). Nothing was published.")
        raise Stop(f"LinkedIn answered {said(status, body, token)}.\n{unsure}")
    return headers.get("x-restli-id") or None


def cmd_post(args):
    path = os.path.abspath(args.draft)
    try:
        with open(path, encoding="utf-8") as f:
            md = f.read()
    except OSError as e:
        raise Stop(f"Cannot read {args.draft}: {e.strerror or e}")
    draft = parse_draft(md)
    live = args.publish and not os.environ.get("DRY_RUN")
    found = problems(draft, path, with_token=live)
    if not live:
        print("DRY RUN: nothing was sent to LinkedIn." + (" DRY_RUN is set, so --publish was ignored." if args.publish else " Add --publish to post it.") + "\n")
        print(describe(draft, path))
        if found:
            print("\nWould refuse to publish:\n" + "\n".join(f"  - {p}" for p in found))
        return 1 if found else 0
    if found:
        raise Stop("Refusing to publish:\n" + "\n".join(f"  - {p}" for p in found))
    today = dt.date.today()
    mark_posted(md, today, POST_LINK)  # prove the file can be marked before anything is sent
    token = keychain_get("access-token")
    member = keychain_get("member-id") or fetch_member_id(token)
    if not member:
        raise Stop(f"LinkedIn would not say who the token belongs to. Nothing was published. Run: {ME} auth")
    urn = publish(draft, token, member)
    link = POST_LINK + urn if urn else None
    print(f"Published: {link}" if link else "Published, but LinkedIn returned no post id. Find the post on your profile.")
    try:
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(mark_posted(md, today, link))
        os.replace(tmp, path)
    except OSError as e:
        raise Stop(f"The post is live, but {args.draft} could not be updated ({e.strerror or e}). By hand: change its "
                   f"status line to '**Status: posted, {long_date(today)}.**' and put the link on its Posted line.")
    rel = os.path.relpath(path, ROOT)
    print(f"Marked {rel} as posted, {long_date(today)}.")
    print("Look at the live post once: an empty line between paragraphs, and the alt text on the image.")
    print(f"Then commit and push {rel} so Monday's digest starts from this post, and add the date and link to the log in PLAN.md.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Publish one LinkedIn feed post draft from distribution/. A dry run unless --publish is given.")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("auth", help="authorise in the browser and store a 60-day token in the Keychain").set_defaults(run=cmd_auth)
    sub.add_parser("status", help="say whether a token is stored and how many days it has left").set_defaults(run=cmd_status)
    post = sub.add_parser("post", help="show what would be posted; with --publish, post it")
    post.add_argument("draft", help="a feed post draft, for example distribution/2026-11-28-linkedin-post.md")
    post.add_argument("--publish", action="store_true", help="really post to LinkedIn and mark the draft as posted")
    post.set_defaults(run=cmd_post)
    args = p.parse_args(argv)
    try:
        return args.run(args)
    except Stop as e:
        print(f"linkedin_post: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nlinkedin_post: stopped.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
