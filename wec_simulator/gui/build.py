"""Build the standalone, offline GUI files from src/.

    python build.py

Each src/NN_*.html gets common.css, common.js and plotly.min.js inlined, so the output in this folder
is a single HTML file that runs in any modern browser with no install and no internet connection.
Plotly.js (MIT licence) is downloaded once into src/.cache/ and verified by SHA-256.
"""
import hashlib
import io
import pathlib
import tarfile
import urllib.request

HERE = pathlib.Path(__file__).parent
SRC = HERE / "src"
PLOTLY_URL = "https://registry.npmjs.org/plotly.js-dist-min/-/plotly.js-dist-min-2.35.2.tgz"
PLOTLY_SHA256 = "6d21266ce1bd7d9e5ab4e115989c70c20de0382fd973a8f26ab58619eba4d603"


def plotly_js():
    cache = SRC / ".cache" / "plotly-2.35.2.min.js"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        tgz = tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(PLOTLY_URL).read()))
        cache.write_bytes(tgz.extractfile("package/plotly.min.js").read())
    data = cache.read_bytes()
    if hashlib.sha256(data).hexdigest() != PLOTLY_SHA256:
        raise SystemExit(f"Checksum mismatch for {cache}; delete it and re-run.")
    return data.decode("utf-8")


def main():
    css = (SRC / "common.css").read_text(encoding="utf-8")
    common = (SRC / "common.js").read_text(encoding="utf-8")
    plotly = plotly_js()
    for page in sorted(SRC.glob("[0-9][0-9]_*.html")):
        html = page.read_text(encoding="utf-8")
        for marker, text in [("/*@CSS*/", css), ("/*@COMMON*/", common), ("/*@PLOTLY*/", plotly)]:
            assert html.count(marker) == 1, (page.name, marker)
            html = html.replace(marker, lambda_safe(text))
        out = HERE / page.name
        out.write_text(html, encoding="utf-8")
        print(f"wrote {out.name} ({out.stat().st_size / 1e6:.1f} MB)")


def lambda_safe(text):
    # keep "</script>" inside inlined JS from closing the tag early
    return text.replace("</script", "<\\/script")


if __name__ == "__main__":
    main()
