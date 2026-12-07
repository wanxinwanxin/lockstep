"""The project's own code, fetched once per run.

verify starts the app in a copy of it, and a requirement on the project itself installs from it: requirements.txt's
`-e .` is kept in the stack's pins as "flaskbb @ file:///lockstep-project", and the resolver and verify put the path of
a copy of the project's code in its place. flaskbb/flaskbb@354bebc: its plugins require FlaskBB, which only its own
`-e .` provides, so without it uv looked for FlaskBB on PyPI, the stack as it is didn't resolve, and verify checked
nothing.
"""
from __future__ import annotations

import atexit
import os
import re
import shutil
import tempfile
import threading
from pathlib import Path

# In a stack's pins: the project's own directory (`-e .`), or a directory in it (`-e ./backend`)
PROJECT_URL = "file:///lockstep-project"

# binary media an app's start never reads (stylesheets and scripts stay: webassets rebuilds missing bundles at start,
# and toddbirchard/flasklogin-tutorial then needs cssmin, which it doesn't install)
ASSETS = (".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".woff", ".woff2", ".ttf", ".eot", ".otf", ".mp4", ".mp3",
          ".webm", ".pdf", ".zip", ".gz", ".psd", ".sketch", ".ipynb")

SOURCE: list = [None]  # the project being checked: its stack's source (a GitHub tree URL, or a directory)
_COPIES: dict[str, Path | str] = {}  # source -> a copy of its code, or why there is none
_LOCK = threading.Lock()


def _inside_link(member) -> bool:
    """A symlink in the archive to a file in the same project: kept (alectrocute/flaskSaaS's app/config.py links to
    config_dev.py, as its Makefile sets it; dropped, `app.config` didn't import and the app never started)."""
    if not member.issym() or member.linkname.startswith("/"):
        return False
    target = os.path.normpath(os.path.join(os.path.dirname(member.name), member.linkname))
    top = member.name.split("/", 1)[0]
    return not target.startswith("..") and target.split("/", 1)[0] == top


def fetch(source: str | None, dest: Path) -> Path | dict | None:
    """The project's code in dest: a GitHub source's tarball (codeload, no API quota), or a copy of the scanned
    directory, so builds and the app's scratch files never land in the user's checkout. None: nothing to fetch."""
    import tarfile
    import urllib.request
    if dest.is_dir() and any(dest.iterdir()):
        tops = [p for p in dest.iterdir() if p.is_dir()]
        return tops[0] if len(tops) == 1 else dest
    m = re.match(r"https://github\.com/([^/]+)/([^/]+)/tree/(.+)$", source or "")
    try:
        if m:
            req = urllib.request.Request(f"https://codeload.github.com/{m[1]}/{m[2]}/tar.gz/{m[3]}",
                                         headers={"User-Agent": "lockstep-verify"})
            tgz = dest.parent / f"{dest.name}.tar.gz"
            with urllib.request.urlopen(req, timeout=120) as resp, open(tgz, "wb") as fh:
                left = 400_000_000  # a big repo's assets (cfpb/consumerfinance.gov's is over 60 MB): streamed, capped
                while left > 0 and (chunk := resp.read(1 << 20)):
                    fh.write(chunk)
                    left -= len(chunk)
            dest.mkdir(parents=True, exist_ok=True)
            with tarfile.open(tgz) as tf:  # no binary media: the app's start never reads them
                members = [x for x in tf.getmembers() if not x.name.startswith("/") and ".." not in x.name.split("/")
                           and (x.isdir() or x.isfile() and not x.name.lower().endswith(ASSETS) or _inside_link(x))]
                tf.extractall(dest, members=members, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
            tops = [p for p in dest.iterdir() if p.is_dir()]
            return tops[0] if len(tops) == 1 else dest
        if source and Path(source).is_dir():
            shutil.copytree(source, dest, ignore=shutil.ignore_patterns(".git", "node_modules", ".venv", "venv", "env",
                                                                        "__pycache__", "*.pyc", "*.sqlite*", "*.db"))
            return dest
        return None
    except Exception as exc:
        return {"skip": f"couldn't fetch the project's code ({type(exc).__name__})"}


def use(source: str | None) -> None:
    SOURCE[0] = source


def root() -> Path | str:
    """A copy of the current project's code, fetched on first use and removed at exit; or why there is none."""
    source = SOURCE[0]
    with _LOCK:
        if source not in _COPIES:
            work = Path(tempfile.mkdtemp(prefix="lockstep-project-"))
            atexit.register(shutil.rmtree, work, True)
            got = fetch(source, work / "project")
            _COPIES[source] = got if isinstance(got, Path) else \
                (got or {}).get("skip") or "no source to fetch the project's code from"
        return _COPIES[source]


def needs(lines: list[str]) -> bool:
    return any(PROJECT_URL in x for x in lines)


def materialize(lines: list[str]) -> tuple[list[str], Path | None, str | None]:
    """The lines with the project's path in place of PROJECT_URL: (lines, the path or None, why it couldn't be)."""
    if not needs(lines):
        return lines, None, None
    r = root()
    if isinstance(r, str):
        return lines, None, f"the project's own code (-e .) couldn't be fetched: {r}"
    return [x.replace(PROJECT_URL, r.as_uri()) for x in lines], r, None


def shown(text: str, path: Path | None) -> str:
    """uv's messages with the copy's path back as the requirement the user wrote."""
    if path is None:
        return text
    return text.replace(path.as_uri(), PROJECT_URL).replace(str(path), ".").replace(PROJECT_URL, ".")
