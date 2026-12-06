"""
Vercel API üzerinden ev-temizlik-sitesi deploy script
Kullanım: VERCEL_TOKEN ortam değişkenini ayarlayıp  python deploy.py
"""
import os
import sys
import hashlib
import json
import urllib.request
import urllib.error

TOKEN = os.environ.get("VERCEL_TOKEN", "")
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_NAME = "bakirkoy-ev-temizlik"

# Sadece bu dosyalar deploy edilir
FILES = [
    "index.html",
    "styles.css",
    "script.js",
    "vercel.json",
    "robots.txt",
    "sitemap.xml",
    # 11 ilçe ev temizliği landing page
    "bakirkoy-ev-temizligi.html",
    "uskudar-ev-temizligi.html",
    "besiktas-ev-temizligi.html",
    "sisli-ev-temizligi.html",
    "beyoglu-ev-temizligi.html",
    "bahcelievler-ev-temizligi.html",
    "avcilar-ev-temizligi.html",
    "kucukcekmece-ev-temizligi.html",
    "zeytinburnu-ev-temizligi.html",
    "merter-ev-temizligi.html",
    "kagithane-ev-temizligi.html",
]


def http_request(url, method="GET", headers=None, data=None):
    req = urllib.request.Request(url, data=data, method=method)
    if headers:
        for k, v in headers.items():
            req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return 0, str(e).encode()


def main():
    if not TOKEN:
        print("HATA: VERCEL_TOKEN ortam değişkeni tanımlı değil.")
        sys.exit(1)
    files_array = []
    print("=" * 60)
    print(f"Project: {PROJECT_NAME}")
    print(f"Dir:     {PROJECT_DIR}")
    print("=" * 60)

    for name in FILES:
        path = os.path.join(PROJECT_DIR, name)
        if not os.path.exists(path):
            print(f"  SKIP {name} (bulunamadi)")
            continue

        with open(path, "rb") as f:
            content = f.read()

        sha = hashlib.sha1(content).hexdigest()
        size = len(content)

        print(f"  UPLOAD {name:20s} {size:>8}B  sha={sha[:10]}... ", end="", flush=True)

        code, body = http_request(
            "https://api.vercel.com/v2/files",
            method="POST",
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "x-vercel-digest": sha,
                "Content-Length": str(size),
                "Content-Type": "application/octet-stream",
            },
            data=content,
        )
        print(f"-> HTTP {code}")
        if code not in (200, 201):
            print(f"     ERR: {body[:200].decode(errors='replace')}")
            sys.exit(1)

        files_array.append({"file": name, "sha": sha, "size": size})

    print()
    print("Deployment olusturuluyor...")

    deploy_body = {
        "name": PROJECT_NAME,
        "files": files_array,
        "target": "production",
        "projectSettings": {
            "framework": None,
            "outputDirectory": None,
            "buildCommand": None,
            "installCommand": None,
            "devCommand": None,
        },
    }

    code, body = http_request(
        "https://api.vercel.com/v13/deployments",
        method="POST",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        data=json.dumps(deploy_body).encode("utf-8"),
    )

    print(f"HTTP {code}")
    try:
        result = json.loads(body)
    except Exception:
        print(body.decode(errors="replace"))
        sys.exit(1)

    if "url" in result:
        print()
        print("=" * 60)
        print(f"  CANLI URL:  https://{result['url']}")
        if result.get("alias"):
            for a in result["alias"]:
                print(f"  ALIAS:      https://{a}")
        print(f"  INSPECT:    {result.get('inspectorUrl', 'N/A')}")
        print("=" * 60)
    else:
        print("HATA:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()
