#!/usr/bin/env python3
"""
Tests for linkedin_post.py. Standard library only.

  python3 scripts/test_linkedin_post.py

Nothing here reaches LinkedIn or the Keychain: the HTTP function and the two
Keychain functions are replaced before every test, and the fake HTTP layer
fails the test on any request it was not told to expect.
"""
import contextlib, datetime as dt, email.message, io, json, os, re, shutil, sys, tempfile, threading, time
import unittest, urllib.error, urllib.parse, urllib.request
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import linkedin_post as lp  # noqa: E402

REPO = os.path.dirname(HERE)
DRAFT_28 = os.path.join(REPO, "distribution", "2026-11-28-linkedin-post.md")
TOKEN = "AQX-fake-token-0123456789"      # made up; not a LinkedIn token
SECRET = "fake-client-secret"            # made up
UPLOAD = "https://api.linkedin.com/mediaUpload/C55/feedshare-uploadedImage/0?ca=vector_feedshare"
ASSET = "urn:li:digitalmediaAsset:C55FAKE"

DRAFT = """# LinkedIn feed post, 1 December 2026

**Status: draft, not posted.** The feed post shape (see `README.md`).
A second line of the status paragraph.

## Pick this up in three steps

1. LinkedIn, Start a post. Add the image
   `distribution/cover.png`: a diagram.
2. Alt text for the image: "A timeline. First this,
   then that; an agent "blocked" at the end."
3. When it is live, tell Claude.

Posted:

Characters: 60.

---

## Body

First paragraph, with a link: https://example.org/#s10

Second paragraph (with brackets) and a wrapped
line that belongs to it.


Third paragraph.

---

## Writing review

Not part of the post.
"""


def headers(**kv):
    m = email.message.Message()
    for k, v in kv.items():
        m[k.replace("_", "-")] = v
    return m


class FakeHTTP:
    """Stands in for lp.http. Answers are queued per (method, url prefix)."""

    def __init__(self):
        self.calls, self.answers = [], []

    def expect(self, method, prefix, status, body=b"", **hdrs):
        self.answers.append((method, prefix, status, headers(**hdrs), body if isinstance(body, bytes) else json.dumps(body).encode()))

    def __call__(self, method, url, headers=None, data=None, timeout=60):
        self.calls.append({"method": method, "url": url, "headers": dict(headers or {}), "data": data})
        if not self.answers:
            raise AssertionError(f"unexpected request: {method} {url}")
        m, prefix, status, h, body = self.answers.pop(0)
        if m != method or not url.startswith(prefix):
            raise AssertionError(f"expected {m} {prefix}, got {method} {url}")
        return status, h, body


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root, True)
        os.mkdir(os.path.join(self.root, "distribution"))
        self.image = os.path.join(self.root, "distribution", "cover.png")
        with open(self.image, "wb") as f:
            f.write(b"\x89PNG fake image bytes")
        self.draft = os.path.join(self.root, "distribution", "2026-12-01-linkedin-post.md")
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT)
        self.http = FakeHTTP()
        self.keys = {"client-id": "fake-client-id", "client-secret": SECRET, "access-token": TOKEN,
                     "token-expires-at": str(int(time.time()) + 30 * 86400 + 60), "member-id": "abc123"}
        for name, new in (("http", self.http), ("keychain_get", self.keys.get),
                          ("keychain_set", self.keys.__setitem__), ("ROOT", self.root)):
            p = mock.patch.object(lp, name, new)
            p.start(); self.addCleanup(p.stop)
        p = mock.patch.dict(os.environ); p.start(); self.addCleanup(p.stop)
        os.environ.pop("DRY_RUN", None)

    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = lp.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def read(self):
        with open(self.draft, encoding="utf-8") as f:
            return f.read()

    def queue_publish(self, post_status=201, **post_headers):
        self.http.expect("POST", lp.REGISTER_URL, 200, {"value": {"asset": ASSET, "uploadMechanism": {
            "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest": {"headers": {}, "uploadUrl": UPLOAD}}}})
        self.http.expect("PUT", UPLOAD, 201)
        if post_status == 201 and not post_headers:
            post_headers = {"X_RestLi_Id": "urn:li:share:7000000000000000001"}
        self.http.expect("POST", lp.POSTS_URL, post_status, b'{"message":"no"}' if post_status != 201 else b"", **post_headers)


class ParseDraft(Base):
    def test_text_keeps_one_empty_line_between_paragraphs(self):
        d = lp.parse_draft(DRAFT)
        self.assertEqual(d["text"], "First paragraph, with a link: https://example.org/#s10\n\n"
                                    "Second paragraph (with brackets) and a wrapped line that belongs to it.\n\n"
                                    "Third paragraph.")
        self.assertEqual(d["paragraphs"], 3)
        self.assertNotIn("Writing review", d["text"])

    def test_image_and_alt_text(self):
        d = lp.parse_draft(DRAFT)
        self.assertEqual(d["image"], "distribution/cover.png")
        self.assertEqual(d["alt"], 'A timeline. First this, then that; an agent "blocked" at the end.')

    def test_status(self):
        self.assertFalse(lp.parse_draft(DRAFT)["posted"])
        self.assertTrue(lp.parse_draft(DRAFT.replace("draft, not posted.", "posted, about 10 November 2026."))["posted"])

    def test_no_alt_text_is_none(self):
        self.assertIsNone(lp.parse_draft(DRAFT.replace("Alt text for the image:", "Describe it:"))["alt"])

    def test_body_must_sit_between_two_rules(self):
        for broken in (DRAFT.replace("## Body", "## Text"),
                       DRAFT.replace("Third paragraph.\n\n---", "Third paragraph."),
                       DRAFT.replace("Characters: 60.\n\n---", "Characters: 60.")):
            with self.assertRaises(lp.Stop):
                lp.parse_draft(broken)

    def test_the_28_november_draft(self):
        with open(DRAFT_28, encoding="utf-8") as f:
            d = lp.parse_draft(f.read())
        self.assertEqual(len(d["text"]), 1225)  # the count the draft file records
        self.assertEqual(d["paragraphs"], 7)
        self.assertEqual(d["text"].count("\n\n"), 6)
        self.assertNotIn("\n\n\n", d["text"])
        self.assertTrue(d["text"].startswith("Updated: the Agent 365 field guide"))
        self.assertTrue(d["text"].endswith("https://rodneymhungu.github.io/agent-365-guide/#s10"))
        self.assertEqual(d["image"], "distribution/2026-11-28-linkedin-cover.png")
        self.assertTrue(d["alt"].startswith("Timeline for Copilot Studio real-time protection in Microsoft Defender."))
        self.assertTrue(d["alt"].endswith("an agent without one runs in audit mode."))
        self.assertFalse(d["posted"])

    def test_only_an_image_inside_the_repository(self):
        self.assertEqual(lp.image_file("distribution/cover.png"), os.path.realpath(self.image))
        outside = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
        outside.close(); self.addCleanup(os.unlink, outside.name)
        self.assertIsNone(lp.image_file(outside.name))
        self.assertIsNone(lp.image_file("../" + os.path.basename(outside.name)))
        self.assertIsNone(lp.image_file("distribution/missing.png"))
        self.assertIsNone(lp.image_file("distribution/2026-12-01-linkedin-post.md"))


class MarkPosted(Base):
    DAY = dt.date(2026, 12, 1)
    LINK = "https://www.linkedin.com/feed/update/urn:li:share:7"

    def test_status_and_posted_lines(self):
        out = lp.mark_posted(DRAFT, self.DAY, self.LINK)
        self.assertIn("**Status: posted, 1 December 2026.** The feed post shape (see `README.md`).", out)
        self.assertIn("\nPosted: 1 December 2026, https://www.linkedin.com/feed/update/urn:li:share:7\n", out)
        # what feedback_collect.last_posted() looks for, in the first 600 characters
        self.assertTrue(re.search(r"\*\*Status: posted", out[:600]))
        # nothing else moved
        self.assertEqual(out.replace("posted, 1 December 2026.", "draft, not posted.").replace(
            "Posted: 1 December 2026, " + self.LINK, "Posted:"), DRAFT)

    def test_adds_a_posted_line_when_there_is_none(self):
        out = lp.mark_posted(DRAFT.replace("Posted:\n\n", ""), self.DAY, self.LINK)
        self.assertIn("A second line of the status paragraph.\n\nPosted: 1 December 2026, " + self.LINK + "\n\n## Pick", out)

    def test_no_post_id(self):
        self.assertIn("Posted: 1 December 2026. LinkedIn returned no post id", lp.mark_posted(DRAFT, self.DAY, None))

    def test_needs_a_status_line(self):
        with self.assertRaises(lp.Stop):
            lp.mark_posted(DRAFT.replace("**Status: draft, not posted.**", "Draft."), self.DAY, self.LINK)


class DryRun(Base):
    def test_prints_what_would_be_sent_and_sends_nothing(self):
        code, out, _ = self.run_cli("post", self.draft)
        self.assertEqual(code, 0)
        self.assertEqual(self.http.calls, [])
        self.assertEqual(self.read(), DRAFT)
        self.assertIn("DRY RUN: nothing was sent to LinkedIn.", out)
        self.assertIn("Third paragraph.", out)
        self.assertIn("with a link: https://example.org/#s10\n\nSecond paragraph", out)
        self.assertIn("Characters:  145 of 1,300", out)
        self.assertIn("distribution/cover.png (21 bytes)", out)
        self.assertIn('an agent "blocked" at the end.', out)
        self.assertNotIn(TOKEN, out)

    def test_works_with_no_token_and_says_so(self):
        del self.keys["access-token"]
        code, out, _ = self.run_cli("post", self.draft)
        self.assertEqual(code, 0)
        self.assertIn("none stored", out)

    def test_dry_run_env_overrides_publish(self):
        os.environ["DRY_RUN"] = "1"
        code, out, _ = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, self.http.calls, self.read()), (0, [], DRAFT))
        self.assertIn("--publish was ignored", out)

    def test_reports_what_would_stop_a_publish(self):
        os.unlink(self.image)
        code, out, _ = self.run_cli("post", self.draft)
        self.assertEqual(code, 1)
        self.assertIn("Would refuse to publish", out)
        self.assertIn("distribution/cover.png is missing", out)


class Publish(Base):
    def test_three_calls_then_the_draft_is_marked(self):
        self.queue_publish()
        code, out, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, err), (0, ""))
        register, upload, post = self.http.calls
        self.assertEqual(self.http.answers, [])

        self.assertEqual((register["method"], register["url"]), ("POST", "https://api.linkedin.com/v2/assets?action=registerUpload"))
        self.assertEqual(json.loads(register["data"]), {"registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"], "owner": "urn:li:person:abc123",
            "serviceRelationships": [{"relationshipType": "OWNER", "identifier": "urn:li:userGeneratedContent"}]}})

        self.assertEqual((upload["method"], upload["url"]), ("PUT", UPLOAD))
        self.assertEqual(upload["data"], b"\x89PNG fake image bytes")

        self.assertEqual((post["method"], post["url"]), ("POST", "https://api.linkedin.com/v2/ugcPosts"))
        self.assertEqual(json.loads(post["data"]), {
            "author": "urn:li:person:abc123", "lifecycleState": "PUBLISHED",
            "specificContent": {"com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": lp.parse_draft(DRAFT)["text"]},
                "shareMediaCategory": "IMAGE",
                "media": [{"status": "READY", "media": ASSET,
                           "description": {"text": 'A timeline. First this, then that; an agent "blocked" at the end.'}}]}},
            "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}})
        self.assertIn("\n\nSecond paragraph", json.loads(post["data"])["specificContent"]["com.linkedin.ugc.ShareContent"]["shareCommentary"]["text"])
        for call in (register, upload, post):
            self.assertEqual(call["headers"]["Authorization"], "Bearer " + TOKEN)
        for call in (register, post):
            self.assertEqual(call["headers"]["X-Restli-Protocol-Version"], "2.0.0")
            self.assertEqual(call["headers"]["Content-Type"], "application/json")

        today = lp.long_date(dt.date.today())
        link = "https://www.linkedin.com/feed/update/urn:li:share:7000000000000000001"
        self.assertEqual(self.read(), lp.mark_posted(DRAFT, dt.date.today(), link))
        self.assertIn(f"**Status: posted, {today}.**", self.read()[:600])
        self.assertIn(f"\nPosted: {today}, {link}\n", self.read())
        self.assertIn("Published: " + link, out)
        self.assertNotIn(TOKEN, out)
        self.assertFalse(os.path.exists(self.draft + ".tmp"))

    def test_post_id_header_is_read_whatever_its_case(self):
        self.queue_publish(x_restli_id="urn:li:ugcPost:42")
        code, out, _ = self.run_cli("post", self.draft, "--publish")
        self.assertEqual(code, 0)
        self.assertIn("https://www.linkedin.com/feed/update/urn:li:ugcPost:42", self.read())

    def test_no_alt_text_sends_no_description(self):
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("Alt text for the image:", "Describe it:"))
        self.queue_publish()
        self.assertEqual(self.run_cli("post", self.draft, "--publish")[0], 0)
        media = json.loads(self.http.calls[2]["data"])["specificContent"]["com.linkedin.ugc.ShareContent"]["media"][0]
        self.assertEqual(media, {"status": "READY", "media": ASSET})

    def test_member_id_is_fetched_when_not_stored(self):
        del self.keys["member-id"]
        self.http.expect("GET", lp.USERINFO_URL, 200, {"sub": "zzz9"})
        self.queue_publish()
        self.assertEqual(self.run_cli("post", self.draft, "--publish")[0], 0)
        self.assertEqual(json.loads(self.http.calls[3]["data"])["author"], "urn:li:person:zzz9")

    def refused(self, expect_in_message):
        before = self.read()
        code, out, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual(code, 1)
        self.assertEqual(self.http.calls, [], "a refused publish must not call LinkedIn")
        self.assertEqual(self.read(), before)
        self.assertIn("Refusing to publish", err)
        self.assertIn(expect_in_message, err)
        self.assertNotIn("Traceback", err)

    def test_refuses_when_already_posted(self):
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("draft, not posted.", "posted, 1 December 2026."))
        self.refused("already marked posted")

    def test_refuses_over_1300_characters(self):
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("Third paragraph.", "x" * 1300))
        self.refused("the limit is 1,300")

    def test_exactly_1300_characters_is_allowed(self):
        short = len(lp.parse_draft(DRAFT.replace("Third paragraph.", ""))["text"]) + 2
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("Third paragraph.", "x" * (1300 - short)))
        self.queue_publish()
        self.assertEqual(self.run_cli("post", self.draft, "--publish")[0], 0)

    def test_refuses_when_the_image_is_missing(self):
        os.unlink(self.image)
        self.refused("distribution/cover.png is missing")

    def test_refuses_when_no_image_is_named(self):
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("`distribution/cover.png`", "the cover"))
        self.refused("name no image file")

    def test_refuses_with_no_token(self):
        del self.keys["access-token"]
        self.refused("no LinkedIn token is stored")

    def test_refuses_with_an_expired_token(self):
        self.keys["token-expires-at"] = str(int(time.time()) - 5)
        self.refused("token expired")

    def test_refuses_a_token_with_no_expiry_on_record(self):
        del self.keys["token-expires-at"]
        self.refused("token expired")

    def test_refuses_a_file_with_no_status_line(self):
        with open(self.draft, "w", encoding="utf-8") as f:
            f.write(DRAFT.replace("**Status: draft, not posted.**", "Draft."))
        self.refused("no '**Status: ...**' line")

    def test_lists_every_reason_at_once(self):
        os.unlink(self.image); del self.keys["access-token"]
        _, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertIn("is missing", err); self.assertIn("no LinkedIn token", err)

    def test_missing_draft_file(self):
        code, _, err = self.run_cli("post", os.path.join(self.root, "nope.md"), "--publish")
        self.assertEqual(code, 1); self.assertIn("Cannot read", err)

    def test_upload_address_outside_linkedin_gets_no_token(self):
        self.http.expect("POST", lp.REGISTER_URL, 200, {"value": {"asset": ASSET, "uploadMechanism": {
            "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest": {"uploadUrl": "https://example.org/upload"}}}})
        # LinkedIn addresses go to the fake; anything else meets the real http(), which must refuse it
        def route(method, url, headers=None, data=None, timeout=60):
            return (self.http if url.startswith("https://api.linkedin.com/") else HttpGuard.real)(method, url, headers, data)

        with mock.patch.object(lp, "http", route), \
                mock.patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("opened a connection")):
            code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual(code, 1)
        self.assertEqual(len(self.http.calls), 1, "only the register call went through")
        self.assertIn("Refusing to send anything to https://example.org", err)
        self.assertIn("Nothing was published", err)
        self.assertEqual(self.read(), DRAFT)

    def test_register_failure_publishes_nothing(self):
        self.http.expect("POST", lp.REGISTER_URL, 403, {"message": "Not enough permissions", "status": 403})
        code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, len(self.http.calls), self.read()), (1, 1, DRAFT))
        self.assertIn("HTTP 403", err); self.assertIn("Nothing was published", err)

    def test_upload_failure_publishes_nothing(self):
        self.http.expect("POST", lp.REGISTER_URL, 200, {"value": {"asset": ASSET, "uploadMechanism": {
            "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest": {"uploadUrl": UPLOAD}}}})
        self.http.expect("PUT", UPLOAD, 400, b"bad image")
        code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, len(self.http.calls), self.read()), (1, 2, DRAFT))
        self.assertIn("image upload failed", err); self.assertIn("Nothing was published", err)

    def test_refused_post_leaves_the_draft_alone(self):
        self.queue_publish(post_status=422)
        code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, self.read()), (1, DRAFT))
        self.assertIn("LinkedIn refused the post (HTTP 422", err); self.assertIn("Nothing was published", err)

    def test_server_error_on_the_post_warns_before_a_second_try(self):
        self.queue_publish(post_status=503)
        code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, self.read()), (1, DRAFT))
        self.assertIn("not certain whether the post went out", err)
        self.assertNotIn("Nothing was published", err)

    def test_rejected_token_says_run_auth(self):
        self.http.expect("POST", lp.REGISTER_URL, 401, json.dumps({"message": "token " + TOKEN + " revoked"}).encode())
        code, _, err = self.run_cli("post", self.draft, "--publish")
        self.assertEqual((code, self.read()), (1, DRAFT))
        self.assertIn("rejected the stored token", err); self.assertIn("auth", err)
        self.assertNotIn(TOKEN, err)

    def test_created_without_an_id_still_marks_the_draft(self):
        self.queue_publish(Content_Length="0")
        code, out, _ = self.run_cli("post", self.draft, "--publish")
        self.assertEqual(code, 0)
        self.assertIn("LinkedIn returned no post id", out)
        self.assertIn("**Status: posted, ", self.read()[:600])
        self.assertIn("LinkedIn returned no post id; add the link by hand.", self.read())


class Auth(Base):
    def test_authorisation_url(self):
        u = urllib.parse.urlsplit(lp.authorisation_url("fake-client-id", "st4te"))
        self.assertEqual((u.scheme, u.netloc, u.path), ("https", "www.linkedin.com", "/oauth/v2/authorization"))
        self.assertEqual(urllib.parse.parse_qs(u.query), {
            "response_type": ["code"], "client_id": ["fake-client-id"], "state": ["st4te"],
            "redirect_uri": ["http://localhost:8765/callback"], "scope": ["openid profile w_member_social"]})
        self.assertIn("scope=openid%20profile%20w_member_social", u.query)
        self.assertNotIn(SECRET, u.query)

    def test_exchange_code(self):
        self.http.expect("POST", lp.TOKEN_URL, 200, {"access_token": TOKEN, "expires_in": 5184000, "scope": "openid,profile,w_member_social"})
        self.assertEqual(lp.exchange_code("the-code", "fake-client-id", SECRET), (TOKEN, 5184000))
        call = self.http.calls[0]
        self.assertEqual(call["url"], "https://www.linkedin.com/oauth/v2/accessToken")
        self.assertEqual(call["headers"]["Content-Type"], "application/x-www-form-urlencoded")
        self.assertEqual(urllib.parse.parse_qs(call["data"].decode()), {
            "grant_type": ["authorization_code"], "code": ["the-code"], "client_id": ["fake-client-id"],
            "client_secret": [SECRET], "redirect_uri": ["http://localhost:8765/callback"]})
        self.assertNotIn(SECRET, call["url"])

    def test_exchange_failure_hides_the_secret(self):
        self.http.expect("POST", lp.TOKEN_URL, 401, json.dumps({"error": "invalid_client", "echo": SECRET}).encode())
        with self.assertRaises(lp.Stop) as cm:
            lp.exchange_code("the-code", "fake-client-id", SECRET)
        self.assertIn("HTTP 401", str(cm.exception)); self.assertNotIn(SECRET, str(cm.exception))

    def run_auth(self):
        self.keys.pop("access-token"); self.keys.pop("token-expires-at"); self.keys.pop("member-id")
        with mock.patch.object(lp, "wait_for_code", return_value="the-code") as wait:
            code, out, err = self.run_cli("auth")
        return code, out, err, wait

    def test_auth_stores_token_expiry_and_member_and_prints_neither_secret(self):
        self.http.expect("POST", lp.TOKEN_URL, 200, {"access_token": TOKEN, "expires_in": 5184000})
        self.http.expect("GET", lp.USERINFO_URL, 200, {"sub": "abc123", "name": "A Member"})
        before = int(time.time())
        code, out, err, wait = self.run_auth()
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(self.keys["access-token"], TOKEN)
        self.assertEqual(self.keys["member-id"], "abc123")
        self.assertAlmostEqual(int(self.keys["token-expires-at"]), before + 5184000, delta=5)
        self.assertEqual(self.http.calls[1]["headers"]["Authorization"], "Bearer " + TOKEN)
        self.assertIn("lasts 60 days", out)
        for secret in (TOKEN, SECRET, "the-code"):
            self.assertNotIn(secret, out + err)
        self.assertEqual(len(wait.call_args[0][0]), 32)  # a fresh state value, 24 random bytes

    def test_auth_without_client_credentials(self):
        del self.keys["client-secret"]
        code, _, err = self.run_cli("auth")
        self.assertEqual((code, self.http.calls), (1, []))
        self.assertIn("No LinkedIn client id and secret found", err)

    def test_auth_stores_nothing_when_the_member_is_unknown(self):
        self.http.expect("POST", lp.TOKEN_URL, 200, {"access_token": TOKEN, "expires_in": 5184000})
        self.http.expect("GET", lp.USERINFO_URL, 403, {"message": "Not enough permissions"})
        code, _, err, _ = self.run_auth()
        self.assertEqual(code, 1)
        self.assertNotIn("access-token", self.keys)
        self.assertIn("Sign In with LinkedIn using OpenID Connect", err)

    def callback(self, query, state="good-state"):
        """Run the loopback listener on a free port and send it one redirect."""
        seen = {}

        def visit(port):
            def go():
                try:  # a stray request for another path is answered 404 and ignored
                    urllib.request.urlopen(f"http://127.0.0.1:{port}/favicon.ico", timeout=5)
                except urllib.error.HTTPError as e:
                    seen["other"] = e.code
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/callback?{query}", timeout=5) as r:
                    seen["page"] = r.read().decode()
            seen["thread"] = threading.Thread(target=go, daemon=True)
            seen["thread"].start()

        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try:
                result = lp.wait_for_code(state, port=0, timeout=10, on_ready=visit)
            except lp.Stop as e:
                result = e
        seen["thread"].join(5)  # let the browser side finish reading the page
        return result, seen, err.getvalue()

    def test_loopback_returns_the_code_and_logs_nothing(self):
        code, seen, logged = self.callback("code=abc-123&state=good-state")
        self.assertEqual(code, "abc-123")
        self.assertEqual(seen.get("other"), 404)
        self.assertIn("Close this tab", seen["page"])
        self.assertEqual(logged, "", "the request line carries the code, so it must not be logged")

    def test_loopback_rejects_a_wrong_state(self):
        result, _, _ = self.callback("code=abc-123&state=someone-else")
        self.assertIsInstance(result, lp.Stop); self.assertIn("state", str(result))

    def test_loopback_reports_a_refusal(self):
        result, _, _ = self.callback("error=user_cancelled_authorize&error_description=The+user+cancelled&state=good-state")
        self.assertIsInstance(result, lp.Stop); self.assertIn("user_cancelled_authorize", str(result))

    def test_loopback_times_out(self):
        with self.assertRaises(lp.Stop) as cm:
            lp.wait_for_code("s", port=0, timeout=0)
        self.assertIn("No answer", str(cm.exception))


class Status(Base):
    def test_days_left(self):
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertIn("Token: stored, 30 days left", out)
        self.assertNotIn(TOKEN, out); self.assertEqual(self.http.calls, [])

    def test_nearly_out(self):
        self.keys["token-expires-at"] = str(int(time.time()) + 86400 + 60)
        out = self.run_cli("status")[1]
        self.assertIn("1 day left", out); self.assertIn("Re-authorise soon", out)

    def test_none_stored(self):
        del self.keys["access-token"]; del self.keys["client-id"]
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertIn("Token: none stored", out); self.assertIn("Client id and secret: not found", out)

    def test_expired(self):
        self.keys["token-expires-at"] = "1790000000"
        self.assertIn("Token: expired on 21 September 2026", self.run_cli("status")[1])

    def test_token_state(self):
        self.keys["token-expires-at"] = "2000000"
        self.assertEqual(lp.token_state(now=2000000 - 86400 * 3 - 1)[:2], ("ok", 3))
        self.assertEqual(lp.token_state(now=2000000)[0], "expired")


class HttpGuard(unittest.TestCase):
    """The real http() and Keychain functions, with the layer below them faked."""
    real = staticmethod(lp.http)
    real_set = staticmethod(lp.keychain_set)
    real_get = staticmethod(lp.keychain_get)

    def test_only_https_linkedin_addresses(self):
        with mock.patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("opened a connection")):
            for url in ("http://api.linkedin.com/v2/ugcPosts", "https://example.org/x", "https://linkedin.com.example.org/x",
                        "https://notlinkedin.com/x", "file:///etc/hosts"):
                with self.assertRaises(lp.Stop, msg=url):
                    self.real("POST", url, {"Authorization": "Bearer " + TOKEN}, b"x")

    def test_redirects_are_not_followed(self):
        self.assertIsNone(lp._NoRedirect().redirect_request(None, None, 302, "Found", {}, "https://example.org/"))

    def test_network_failure_is_a_plain_message(self):
        with mock.patch("urllib.request.OpenerDirector.open", side_effect=OSError("no route")):
            with self.assertRaises(lp.Unreachable) as cm:
                self.real("GET", "https://api.linkedin.com/v2/userinfo")
        self.assertIn("Could not reach api.linkedin.com", str(cm.exception))

    def test_keychain_set_keeps_the_value_off_the_command_line(self):
        ran = []

        def fake_run(argv, **kw):
            ran.append((argv, kw.get("input")))
            return mock.Mock(returncode=0, stdout=TOKEN + "\n" if "find-generic-password" in argv else "")

        with mock.patch.object(lp.subprocess, "run", fake_run):
            self.real_set("access-token", TOKEN)
        (argv, typed), (find, _) = ran
        self.assertEqual(argv, ["security", "-i"])
        self.assertIn(f'-s agent-365-guide-linkedin -a access-token', typed)
        self.assertIn(f'-w "{TOKEN}"', typed)
        self.assertNotIn(TOKEN, " ".join(find))
        self.assertEqual(find[:2], ["security", "find-generic-password"])

    def test_keychain_set_notices_a_failed_write(self):
        with mock.patch.object(lp.subprocess, "run", return_value=mock.Mock(returncode=44, stdout="")):
            with self.assertRaises(lp.Stop):
                self.real_set("access-token", TOKEN)

    def test_keychain_set_refuses_a_value_that_could_break_out_of_the_command(self):
        with mock.patch.object(lp.subprocess, "run", side_effect=AssertionError("ran security")):
            for bad in ('abc" -a other', "two\nlines", "back\\slash", ""):
                with self.assertRaises(lp.Stop):
                    self.real_set("access-token", bad)

    def test_keychain_get(self):
        with mock.patch.dict(os.environ, {"LINKEDIN_CLIENT_ID": "from-env", "LINKEDIN_CLIENT_SECRET": ""}):
            with mock.patch.object(lp.subprocess, "run", return_value=mock.Mock(returncode=0, stdout="from-keychain\n")) as run:
                self.assertEqual(self.real_get("client-id"), "from-env")
                run.assert_not_called()
                self.assertEqual(self.real_get("client-secret"), "from-keychain")
                self.assertEqual(run.call_args[0][0], ["security", "find-generic-password", "-s", "agent-365-guide-linkedin", "-a", "client-secret", "-w"])
            with mock.patch.object(lp.subprocess, "run", return_value=mock.Mock(returncode=44, stdout="")):
                self.assertIsNone(self.real_get("access-token"))
            with mock.patch.object(lp.subprocess, "run", side_effect=FileNotFoundError()):
                self.assertIsNone(self.real_get("access-token"))


class RepositoryDraft(Base):
    """The dry run against the real 28 November draft, which must stay a draft."""

    def test_dry_run_leaves_the_28_november_draft_untouched(self):
        with open(DRAFT_28, "rb") as f:
            before = f.read()
        with mock.patch.object(lp, "ROOT", REPO):
            code, out, _ = self.run_cli("post", DRAFT_28)
        with open(DRAFT_28, "rb") as f:
            self.assertEqual(f.read(), before)
        self.assertEqual((code, self.http.calls), (0, []))
        self.assertIn("Characters:  1,225 of 1,300", out)
        self.assertIn("distribution/2026-11-28-linkedin-cover.png (189,595 bytes)", out)


if __name__ == "__main__":
    unittest.main()
