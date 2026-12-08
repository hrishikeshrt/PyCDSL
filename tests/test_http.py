"""Offline HTTP regressions with Brotli HTML and dictionary ZIP responses."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from threading import Thread
from types import SimpleNamespace
from zipfile import ZipFile

import brotli
import pytest
import requests

import pycdsl.corpus as corpus
import pycdsl.lexicon as lexicon
from pycdsl.constants import HTTP_HEADERS, HTTP_TIMEOUT


@pytest.fixture
def website():
    """Serve the index, download page and archive without external access."""
    archive = BytesIO()
    with ZipFile(archive, "w") as output:
        output.writestr("web/sqlite/mw.sqlite", b"dictionary fixture")
    index = b"""<table><tr>
        <td>MW</td><td>1899</td><td><a>Monier-Williams</a></td>
        <td><a title="Downloads" href="/download.html">Download</a></td>
        </tr></table>"""
    download_page = (
        b'<div id="footer"><p>Last modified: 2026-12-08</p></div>'
        b'<ul><li><a href="mw.web.zip">'
        b"Directory 'web' containing displays</a></li></ul>"
    )
    state = SimpleNamespace(
        status=200, requests=[], archive=archive.getvalue()
    )
    pages = {
        "/": (index, "text/html"),
        "/download.html": (download_page, "text/html"),
        "/mw.web.zip": (state.archive, "application/zip"),
    }

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.respond()

        def do_HEAD(self):
            self.respond(head=True)

        def respond(self, head=False):
            state.requests.append(
                (self.command, self.path, dict(self.headers))
            )
            status = state.status
            if any(self.headers.get(key) != value
                   for key, value in HTTP_HEADERS.items()):
                status = 403
            body, content_type = pages.get(self.path, (b"", "text/html"))
            if status != 200:
                body = b"<html><h1>Request failed</h1></html>"
            # ZIPs are already compressed; Cologne compresses the HTML pages.
            compressed = content_type == "text/html"
            encoded = brotli.compress(body) if compressed else body
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            if compressed:
                self.send_header("Content-Encoding", "br")
            self.send_header("Content-Length", str(len(encoded)))
            self.end_headers()
            if not head:
                self.wfile.write(encoded)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    state.url = f"http://127.0.0.1:{server.server_port}"
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield state
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def dictionary(website):
    return lexicon.CDSLDict(
        id="MW", date="1899", name="Monier-Williams",
        url=f"{website.url}/download.html",
    )


def test_corpus_headers_and_brotli(website, monkeypatch, tmp_path):
    monkeypatch.setattr(corpus, "SERVER_URL", website.url)
    dictionaries = corpus.CDSLCorpus(data_dir=tmp_path).available_dicts
    assert set(dictionaries) == {"MW"}
    assert dictionaries["MW"].url == f"{website.url}/download.html"
    assert website.requests[0][2]["User-Agent"].startswith("PyCDSL/")
    assert website.requests[0][2]["Accept-Encoding"] == "gzip, deflate, br"


def test_dictionary_download_with_brotli_page(website, tmp_path):
    cdsl_dict = dictionary(website)
    assert cdsl_dict.download(tmp_path)
    assert (tmp_path / "web/sqlite/mw.sqlite").read_bytes() == (
        b"dictionary fixture"
    )
    assert (tmp_path / "last_modified.txt").read_text() == "2026-12-08"
    assert [(method, path) for method, path, _ in website.requests] == [
        ("GET", "/download.html"),
        ("HEAD", "/mw.web.zip"),
        ("GET", "/mw.web.zip"),
    ]
    # An unchanged date must not download the archive again.
    assert cdsl_dict.download(tmp_path)
    assert sum(
        method == "GET" and path == "/mw.web.zip"
        for method, path, _ in website.requests
    ) == 1


@pytest.mark.parametrize("status", [403, 500])
@pytest.mark.parametrize("target", ["corpus", "dictionary"])
def test_http_error_precedes_html_parsing(
    website, monkeypatch, tmp_path, status, target
):
    website.status = status
    monkeypatch.setattr(corpus, "SERVER_URL", website.url)
    with pytest.raises(requests.HTTPError) as error:
        if target == "corpus":
            corpus.CDSLCorpus(data_dir=tmp_path)
        else:
            dictionary(website).download(tmp_path)
    assert error.value.response.status_code == status
    assert not (tmp_path / "last_modified.txt").exists()


def test_downloader_receives_private_headers_and_timeout(
    website, monkeypatch, tmp_path
):
    original_headers = HTTP_HEADERS.copy()

    def resume_download(url, download_path, headers, timeout):
        assert url == f"{website.url}/mw.web.zip"
        assert headers == original_headers
        assert headers is not HTTP_HEADERS
        assert timeout == HTTP_TIMEOUT
        # requests_downloader mutates its headers when resuming a file.
        headers["Range"] = "bytes=42-"
        download_path.write_bytes(website.archive)
        return True

    monkeypatch.setattr(lexicon, "download", resume_download)
    assert dictionary(website).download(tmp_path)
    assert HTTP_HEADERS == original_headers


@pytest.mark.parametrize("target", ["corpus", "dictionary"])
def test_page_timeout_is_forwarded(monkeypatch, tmp_path, target):
    def timeout_request(url, *, headers, timeout):
        assert timeout == HTTP_TIMEOUT
        raise requests.Timeout("server did not respond")

    monkeypatch.setattr(requests, "get", timeout_request)
    with pytest.raises(requests.Timeout, match="server did not respond"):
        if target == "corpus":
            corpus.CDSLCorpus(data_dir=tmp_path)
        else:
            lexicon.CDSLDict(
                id="MW", date="1899", name="Monier-Williams",
                url="http://unused.invalid/download.html",
            ).download(tmp_path)
