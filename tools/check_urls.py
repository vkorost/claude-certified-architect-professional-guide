"""Verify that every URL cited in the book resolves to a real page.

WHY A STATUS CODE IS NOT ENOUGH. platform.claude.com serves **HTTP 200 for pages
that do not exist**, rendering a generic shell instead of a 404:

    GET /docs/en/build-with-claude/definitely-not-a-real-page-xyz  -> 200
    GET /docs/en/certifications                                    -> 200

Both are 200 and neither exists. The discriminator is the <title>:

    <title>Citations - Claude Platform Docs</title>   real page
    <title>Documentation | Claude Platform</title>    does not exist

That is how an invented citation (platform.claude.com/docs/en/certifications)
shipped into two endnotes of this book and was caught only by hand. A citation
nobody resolved is worse than no citation, because it reads as evidence.

code.claude.com, www.anthropic.com and modelcontextprotocol.io return honest
404s, so for those the status code is sufficient.

Discovery of the 200-for-nonexistent behavior came from the session revising the
sibling CCDV-F book, 2026-11-30.

Usage:  python tools/check_urls.py book/chapters
        python tools/check_urls.py book/chapters --only platform.claude.com
Exit:   0 all cited URLs resolve, 1 at least one does not, 2 bad usage.
"""
import os
import re
import sys
import urllib.request
import urllib.error

LINK = re.compile(r"\[([^\]]*)\]\((https?://[^)]+)\)")

# Hosts whose 200 cannot be trusted, mapped to the <title> prefix/suffix that
# marks a REAL page. Anything else on these hosts is treated as missing.
TITLE_HOSTS = {
    "platform.claude.com": {
        "real_suffix": "- Claude Platform Docs",
        "shell_title": "Documentation | Claude Platform",
    },
}

UA = "Mozilla/5.0 (compatible; link-check)"


def fetch(url, want_body):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.getcode()
            body = r.read(20000).decode("utf-8", "replace") if want_body else ""
            return code, body, r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, "", url
    except Exception as e:                      # noqa: BLE001
        return 0, "ERR:%s" % e, url


def title_of(body):
    m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def host_of(url):
    m = re.match(r"https?://([^/]+)", url)
    return m.group(1).lower() if m else ""


def verdict(url):
    host = host_of(url)
    rule = TITLE_HOSTS.get(host)
    code, body, final = fetch(url, want_body=bool(rule))
    if code == 0:
        return "ERROR", body[:60], final
    if rule:
        if code != 200:
            return "DEAD", "HTTP %d" % code, final
        t = title_of(body)
        if t == rule["shell_title"] or not t.endswith(rule["real_suffix"]):
            return "DEAD", "title=%r (page does not exist)" % t[:48], final
        return "OK", t[:48], final
    if 200 <= code < 300:
        return "OK", "HTTP %d" % code, final
    return "DEAD", "HTTP %d" % code, final


def main(argv):
    paths, only = [], None
    i = 0
    while i < len(argv):
        if argv[i] == "--only":
            i += 1
            only = argv[i]
        else:
            paths.append(argv[i])
        i += 1
    if not paths:
        print(__doc__)
        return 2
    targets = []
    for a in paths:
        if os.path.isdir(a):
            targets += [os.path.join(a, f) for f in sorted(os.listdir(a))
                        if f.endswith(".md")]
        else:
            targets.append(a)
    seen = {}
    for p in targets:
        text = open(p, encoding="utf-8").read()
        for _, url in LINK.findall(text):
            url = url.rstrip(".,;")
            if only and only not in url:
                continue
            seen.setdefault(url, []).append(os.path.basename(p))
    if not seen:
        print("check_urls: NOTHING TO CHECK. %d file(s) read, 0 URLs found."
              % len(targets), file=sys.stderr)
        return 2
    print("check_urls: %d distinct URL(s) across %d file(s)\n"
          % (len(seen), len(targets)))
    bad = 0
    for url in sorted(seen):
        state, detail, _ = verdict(url)
        if state != "OK":
            bad += 1
            print("  %-5s %s" % (state, url))
            print("        %s" % detail)
            print("        cited in: %s" % ", ".join(sorted(set(seen[url]))))
    print("\ncheck_urls: %d URL(s) checked, %d unreachable" % (len(seen), bad))
    print("""
COVERS:        whether each cited URL resolves to a page that exists, using a
               <title> test on hosts that serve 200 for missing pages and a
               status check elsewhere.
DOES NOT COVER: whether the page says what the endnote claims it says, whether
               the right page was cited, or whether a redirect quietly served
               a different page's content under this URL.""")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
