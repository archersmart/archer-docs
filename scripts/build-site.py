#!/usr/bin/env python3
"""Build, validate, and preview bilingual versioned Archer documentation."""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
CONFIG_DIR = REPO_ROOT / "config"
BUILD_DIR = REPO_ROOT / ".build"
SITE_DIR = REPO_ROOT / "site"
VERSIONS_FILE = REPO_ROOT / "versions.json"

SUPPORTED_LOCALES = ("zh", "en")
SHARED_DOC_ENTRIES = ("assets", "stylesheets", "javascripts")
SITE_ORIGIN = "https://docs.archersmart.ai"
VERSION_PATTERN = re.compile(r"^v\d+\.\d+(?:\.\d+)?(?:-[a-z0-9.-]+)?$")
HEADING_ANCHOR_RE = re.compile(r"^\s{0,3}#{1,6}\s+.*?\{\s*#([A-Za-z0-9_.:-]+)\s*\}\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"Expected YAML mapping in {path}")
    return data


def load_versions(repo_root: Path = REPO_ROOT) -> list[dict[str, Any]]:
    versions_path = repo_root / "versions.json"
    if not versions_path.is_file():
        raise FileNotFoundError(f"Missing versions manifest: {versions_path}")
    data = json.loads(versions_path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("versions.json must be a non-empty JSON array")

    seen: set[str] = set()
    latest_count = 0
    for idx, entry in enumerate(data):
        if not isinstance(entry, dict):
            raise ValueError(f"versions.json[{idx}] must be an object")
        version = entry.get("version")
        if not isinstance(version, str) or not VERSION_PATTERN.match(version):
            raise ValueError(f"Invalid version string in versions.json[{idx}]: {version!r}")
        if version in seen:
            raise ValueError(f"Duplicate version in versions.json: {version}")
        seen.add(version)

        aliases = entry.get("aliases", [])
        if not isinstance(aliases, list) or not all(isinstance(a, str) for a in aliases):
            raise ValueError(f"Invalid aliases for {version}: {aliases!r}")
        if "latest" in aliases:
            latest_count += 1

    if latest_count != 1:
        raise ValueError(
            f"versions.json must have exactly one version aliased as 'latest', found {latest_count}"
        )
    return data


def collect_markdown_files(locale_dir: Path) -> list[str]:
    if not locale_dir.is_dir():
        return []
    return sorted(
        p.relative_to(locale_dir).as_posix()
        for p in locale_dir.rglob("*.md")
        if p.is_file()
    )


def extract_explicit_anchors(md_path: Path) -> set[str]:
    anchors: set[str] = set()
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in md_path.read_text(encoding="utf-8").splitlines():
        fence_match = FENCE_RE.match(line)
        if fence_match:
            token = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = token[0]
                fence_len = len(token)
            elif token[0] == fence_char and len(token) >= fence_len:
                in_fence = False
            continue
        if in_fence:
            continue
        anchor_match = HEADING_ANCHOR_RE.match(line)
        if anchor_match:
            anchors.add(anchor_match.group(1))
    return anchors


def extract_nav_paths(nav_node: Any) -> list[str]:
    paths: list[str] = []
    if isinstance(nav_node, str):
        if nav_node.endswith(".md"):
            paths.append(nav_node)
    elif isinstance(nav_node, list):
        for item in nav_node:
            paths.extend(extract_nav_paths(item))
    elif isinstance(nav_node, dict):
        for value in nav_node.values():
            paths.extend(extract_nav_paths(value))
    return paths


def check_pairing(repo_root: Path = REPO_ROOT) -> None:
    errors: list[str] = []
    docs_root = repo_root / "docs"
    zh_dir = docs_root / "zh"
    en_dir = docs_root / "en"

    zh_files = set(collect_markdown_files(zh_dir))
    en_files = set(collect_markdown_files(en_dir))

    if not zh_files:
        errors.append(f"No Markdown files found under {zh_dir}")
    if not en_files:
        errors.append(f"No Markdown files found under {en_dir}")

    missing_en = sorted(zh_files - en_files)
    extra_en = sorted(en_files - zh_files)
    if missing_en:
        errors.append(
            "Pages present in docs/zh/ but missing in docs/en/:\n  - "
            + "\n  - ".join(missing_en)
        )
    if extra_en:
        errors.append(
            "Pages present in docs/en/ but missing in docs/zh/:\n  - "
            + "\n  - ".join(extra_en)
        )

    for rel in sorted(zh_files & en_files):
        zh_anchors = extract_explicit_anchors(zh_dir / rel)
        en_anchors = extract_explicit_anchors(en_dir / rel)
        if zh_anchors != en_anchors:
            missing_a = sorted(zh_anchors - en_anchors)
            extra_a = sorted(en_anchors - zh_anchors)
            parts: list[str] = []
            if missing_a:
                parts.append(f"missing in en: {', '.join(missing_a)}")
            if extra_a:
                parts.append(f"extra in en: {', '.join(extra_a)}")
            errors.append(f"Explicit anchor mismatch in {rel}: {'; '.join(parts)}")

    nav_zh_path = repo_root / "config" / "nav.zh.yml"
    nav_en_path = repo_root / "config" / "nav.en.yml"
    nav_zh = extract_nav_paths(load_yaml(nav_zh_path).get("nav", []))
    nav_en = extract_nav_paths(load_yaml(nav_en_path).get("nav", []))
    if nav_zh != nav_en:
        zh_set, en_set = set(nav_zh), set(nav_en)
        diff_parts: list[str] = []
        if zh_set - en_set:
            diff_parts.append(f"only in nav.zh.yml: {sorted(zh_set - en_set)}")
        if en_set - zh_set:
            diff_parts.append(f"only in nav.en.yml: {sorted(en_set - zh_set)}")
        if not diff_parts:
            diff_parts.append("navigation page ordering differs between nav.zh.yml and nav.en.yml")
        errors.append("Navigation parity check failed: " + "; ".join(diff_parts))

    for locale, nav_paths, file_set in (
        ("zh", nav_zh, zh_files),
        ("en", nav_en, en_files),
    ):
        missing_files = sorted(set(nav_paths) - file_set)
        if missing_files:
            errors.append(
                f"nav.{locale}.yml references non-existent docs/{locale}/ files: "
                + ", ".join(missing_files)
            )
        unreferenced = sorted(file_set - set(nav_paths))
        if unreferenced:
            errors.append(
                f"docs/{locale}/ has pages not listed in nav.{locale}.yml: "
                + ", ".join(unreferenced)
            )

    if errors:
        print("Bilingual pairing check FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  * {err}", file=sys.stderr)
        raise SystemExit(1)

    print(
        f"Bilingual pairing check OK: {len(zh_files)} paired zh/en pages, "
        "matching explicit anchors and navigation."
    )


def remove_path(target: Path) -> None:
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif target.is_dir():
        shutil.rmtree(target)


def mirror_tree_with_file_symlinks(src_dir: Path, dst_dir: Path) -> None:
    """Create real subdirectories under dst_dir and symlink each file from src_dir.

    Zensical's directory walker does not traverse symlinked directories, so
    directories must be real while leaf files stay symlinked for zero-copy builds
    and live reload.
    """
    dst_dir.mkdir(parents=True, exist_ok=True)
    for root, dirs, files in os.walk(src_dir):
        rel_root = Path(root).relative_to(src_dir)
        target_root = dst_dir / rel_root
        target_root.mkdir(parents=True, exist_ok=True)
        for dirname in dirs:
            (target_root / dirname).mkdir(parents=True, exist_ok=True)
        for filename in files:
            src_file = Path(root) / filename
            os.symlink(src_file.resolve(), target_root / filename)


def stage_locale(
    *,
    repo_root: Path,
    stage_root: Path,
    lang: str,
    version_label: str,
    site_dir: Path,
    is_latest: bool = False,
    local: bool = False,
) -> Path:
    if lang not in SUPPORTED_LOCALES:
        raise ValueError(f"Unsupported locale: {lang!r}. Expected one of {SUPPORTED_LOCALES}")

    base_config = load_yaml(repo_root / "mkdocs.yml")
    locale_config = load_yaml(repo_root / "config" / f"nav.{lang}.yml")

    stage_dir = stage_root / lang
    stage_docs = stage_dir / "docs"
    stage_dir.mkdir(parents=True, exist_ok=True)
    remove_path(stage_docs)
    stage_docs.mkdir(parents=True, exist_ok=True)

    locale_src = repo_root / "docs" / lang
    if not locale_src.is_dir():
        raise FileNotFoundError(f"Missing locale docs directory: {locale_src}")

    mirror_tree_with_file_symlinks(locale_src, stage_docs)

    for shared_name in SHARED_DOC_ENTRIES:
        shared_src = repo_root / "docs" / shared_name
        if shared_src.is_dir():
            mirror_tree_with_file_symlinks(shared_src, stage_docs / shared_name)
        elif shared_src.is_file():
            os.symlink(shared_src.resolve(), stage_docs / shared_name)

    overrides_dir = repo_root / "overrides"
    rel_overrides = os.path.relpath(overrides_dir.resolve(), stage_dir.resolve())

    merged = dict(base_config)
    merged["site_name"] = locale_config.get("site_name", base_config.get("site_name", "Archer"))
    merged["site_description"] = locale_config.get(
        "site_description", base_config.get("site_description", "")
    )
    merged["docs_dir"] = "docs"
    merged["site_dir"] = "site"

    if local:
        merged.pop("site_url", None)
    else:
        canonical_segment = "latest" if is_latest else version_label
        merged["site_url"] = f"{SITE_ORIGIN}/{canonical_segment}/{lang}/"

    theme = dict(merged.get("theme", {}))
    theme["language"] = lang
    theme["custom_dir"] = rel_overrides

    palette = []
    for entry in theme.get("palette", []):
        item = dict(entry)
        toggle = dict(item.get("toggle", {}))
        if item.get("scheme") == "default" and "palette_toggle_dark" in locale_config:
            toggle["name"] = locale_config["palette_toggle_dark"]
        elif item.get("scheme") == "slate" and "palette_toggle_light" in locale_config:
            toggle["name"] = locale_config["palette_toggle_light"]
        if toggle:
            item["toggle"] = toggle
        palette.append(item)
    theme["palette"] = palette
    merged["theme"] = theme

    extra = dict(merged.get("extra", {}))
    extra["archer_version"] = version_label
    extra["archer_locale"] = lang
    if local:
        extra["alternate"] = [
            {"name": "简体中文", "link": "./", "lang": "zh"},
            {"name": "English", "link": "./", "lang": "en"},
        ]
    else:
        alt_segment = "latest" if is_latest else version_label
        extra["alternate"] = [
            {"name": "简体中文", "link": f"/{alt_segment}/zh/", "lang": "zh"},
            {"name": "English", "link": f"/{alt_segment}/en/", "lang": "en"},
        ]
    merged["extra"] = extra
    merged["nav"] = locale_config["nav"]

    config_path = stage_dir / "mkdocs.yml"
    config_path.write_text(
        yaml.safe_dump(merged, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return config_path


def find_zensical_bin() -> str:
    candidate = Path(sys.executable).parent / "zensical"
    if candidate.is_file():
        return str(candidate)
    resolved = shutil.which("zensical")
    if resolved:
        return resolved
    raise FileNotFoundError("Could not locate 'zensical' executable in the current environment")


def run_zensical_build(config_path: Path, strict: bool = True) -> None:
    cmd = [find_zensical_bin(), "build", "-f", config_path.name, "--clean"]
    if strict:
        cmd.append("--strict")
    subprocess.run(cmd, cwd=config_path.parent, check=True)


def render_locale_redirector(target_prefix: str, title: str) -> str:
    zh_href = f"{target_prefix}zh/"
    en_href = f"{target_prefix}en/"
    prefix_json = json.dumps(target_prefix)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="robots" content="noindex">
  <script>
    (function () {{
      var prefix = {prefix_json};
      var storageKey = 'archer-docs-lang';
      var lang = null;
      try {{
        var saved = window.localStorage.getItem(storageKey);
        if (saved === 'zh' || saved === 'en') lang = saved;
      }} catch (_) {{}}
      if (!lang) {{
        var langs = (navigator.languages && navigator.languages.length)
          ? navigator.languages
          : [navigator.language || navigator.userLanguage || 'en'];
        lang = 'en';
        for (var i = 0; i < langs.length; i++) {{
          var code = String(langs[i] || '').toLowerCase();
          if (code === 'zh' || code.indexOf('zh-') === 0 || code.indexOf('zh_') === 0) {{
            lang = 'zh';
            break;
          }}
          if (code === 'en' || code.indexOf('en-') === 0 || code.indexOf('en_') === 0) {{
            lang = 'en';
            break;
          }}
        }}
      }}
      window.location.replace(prefix + lang + '/' + window.location.search + window.location.hash);
    }})();
  </script>
  <noscript>
    <meta http-equiv="refresh" content="0; url={en_href}">
  </noscript>
  <style>
    :root {{ color-scheme: light dark; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", sans-serif;
      background: #ffffff;
      color: #0f1115;
    }}
    @media (prefers-color-scheme: dark) {{
      body {{ background: #151517; color: #f9fafb; }}
      a {{ color: #679efe; border-color: rgba(255,255,255,0.16); }}
    }}
    main {{ text-align: center; padding: 2rem; }}
    h1 {{ font-size: 1.25rem; margin: 0 0 0.75rem; }}
    p {{ margin: 0 0 1.25rem; opacity: 0.75; font-size: 0.92rem; }}
    .links {{ display: flex; gap: 0.75rem; justify-content: center; flex-wrap: wrap; }}
    a {{
      display: inline-block;
      padding: 0.5rem 1.1rem;
      border-radius: 8px;
      border: 1px solid rgba(0, 0, 0, 0.14);
      color: #2952d3;
      text-decoration: none;
      font-weight: 600;
    }}
  </style>
</head>
<body>
  <main>
    <h1>{title}</h1>
    <p>Redirecting to your preferred language / 正在跳转至对应语言文档…</p>
    <div class="links">
      <a href="{zh_href}">简体中文</a>
      <a href="{en_href}">English</a>
    </div>
  </main>
</body>
</html>
"""


def render_404_page() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>404 - Archer Documentation</title>
  <style>
    :root { color-scheme: light dark; }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", sans-serif;
      background: #ffffff;
      color: #0f1115;
    }
    @media (prefers-color-scheme: dark) {
      body { background: #151517; color: #f9fafb; }
      a { color: #679efe; border-color: rgba(255,255,255,0.16); }
    }
    main { text-align: center; padding: 2rem; max-width: 480px; }
    h1 { font-size: 2rem; margin: 0 0 0.5rem; }
    p { margin: 0 0 1.5rem; opacity: 0.78; line-height: 1.6; font-size: 0.94rem; }
    .links { display: flex; gap: 0.75rem; justify-content: center; flex-wrap: wrap; }
    a {
      display: inline-block;
      padding: 0.55rem 1.15rem;
      border-radius: 8px;
      border: 1px solid rgba(0, 0, 0, 0.14);
      color: #2952d3;
      text-decoration: none;
      font-weight: 600;
    }
  </style>
</head>
<body>
  <main>
    <h1>404</h1>
    <p>Page not found. / 未找到该文档页面。</p>
    <div class="links">
      <a href="/latest/zh/">简体中文文档</a>
      <a href="/latest/en/">English Documentation</a>
    </div>
  </main>
</body>
</html>
"""


class ImgSrcCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.srcs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "img":
            return
        for key, value in attrs:
            if key.lower() == "src" and value:
                self.srcs.append(value)


def check_built_images(site_dir: Path) -> None:
    broken: list[str] = []
    checked = 0
    for html_file in sorted(site_dir.rglob("*.html")):
        parser = ImgSrcCollector()
        parser.feed(html_file.read_text(encoding="utf-8", errors="ignore"))
        for raw_src in parser.srcs:
            if raw_src.startswith(("http://", "https://", "data:", "//")):
                continue
            cleaned = urllib.parse.unquote(raw_src.split("#", 1)[0].split("?", 1)[0])
            if not cleaned:
                continue
            checked += 1
            if cleaned.startswith("/"):
                resolved = (site_dir / cleaned.lstrip("/")).resolve()
            else:
                resolved = (html_file.parent / cleaned).resolve()
            if not resolved.is_file():
                rel_html = html_file.relative_to(site_dir).as_posix()
                broken.append(f"{rel_html} -> {raw_src}")

    if broken:
        print(f"Image integrity check FAILED ({len(broken)} broken):", file=sys.stderr)
        for item in broken[:50]:
            print(f"  * {item}", file=sys.stderr)
        raise SystemExit(1)

    print(f"Image integrity check OK: verified {checked} <img> references across {site_dir}.")


def build_version_tree(
    *,
    source_root: Path,
    stage_root: Path,
    version_label: str,
    is_latest: bool,
    output_version_dir: Path,
) -> None:
    for lang in SUPPORTED_LOCALES:
        target_dir = output_version_dir / lang
        config_path = stage_locale(
            repo_root=source_root,
            stage_root=stage_root,
            lang=lang,
            version_label=version_label,
            site_dir=stage_root / lang / "site",
            is_latest=is_latest,
            local=False,
        )
        print(f"Building {version_label}/{lang} ...")
        run_zensical_build(config_path, strict=True)
        built_site = config_path.parent / "site"
        remove_path(target_dir)
        target_dir.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(built_site, target_dir)

    (output_version_dir / "index.html").write_text(
        render_locale_redirector("./", f"Archer Documentation ({version_label})"),
        encoding="utf-8",
    )


def build_all(all_versions: bool = False, skip_pairing: bool = False) -> None:
    versions = load_versions(REPO_ROOT)
    if not skip_pairing:
        check_pairing(REPO_ROOT)

    remove_path(SITE_DIR)
    SITE_DIR.mkdir(parents=True, exist_ok=True)

    latest_version: str | None = None
    public_versions: list[dict[str, Any]] = []

    for entry in versions:
        version_label = entry["version"]
        ref = entry.get("ref", "HEAD")
        aliases = entry.get("aliases", [])
        is_latest = "latest" in aliases
        if is_latest:
            latest_version = version_label

        public_entry = {
            "version": version_label,
            "title": entry.get("title", version_label),
            "aliases": aliases,
        }

        if ref == "HEAD":
            build_version_tree(
                source_root=REPO_ROOT,
                stage_root=BUILD_DIR,
                version_label=version_label,
                is_latest=is_latest,
                output_version_dir=SITE_DIR / version_label,
            )
            public_versions.append(public_entry)
        elif all_versions:
            with tempfile.TemporaryDirectory(prefix=f"archer-docs-{version_label}-") as tmp:
                tmp_path = Path(tmp)
                wt_dir = tmp_path / "worktree"
                stage_dir = tmp_path / "stage"
                subprocess.run(
                    ["git", "worktree", "add", "--detach", str(wt_dir), ref],
                    cwd=REPO_ROOT,
                    check=True,
                )
                try:
                    build_version_tree(
                        source_root=wt_dir,
                        stage_root=stage_dir,
                        version_label=version_label,
                        is_latest=is_latest,
                        output_version_dir=SITE_DIR / version_label,
                    )
                finally:
                    subprocess.run(
                        ["git", "worktree", "remove", "--force", str(wt_dir)],
                        cwd=REPO_ROOT,
                        check=False,
                    )
            public_versions.append(public_entry)
        else:
            print(
                f"Skipping archived version {version_label} (ref={ref!r}); "
                "pass --all-versions (or ALL_VERSIONS=1) to include it."
            )
            public_versions.append(public_entry)

    if latest_version and (SITE_DIR / latest_version).is_dir():
        shutil.copytree(SITE_DIR / latest_version, SITE_DIR / "latest")

    (SITE_DIR / "versions.json").write_text(
        json.dumps(public_versions, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (SITE_DIR / "index.html").write_text(
        render_locale_redirector("./latest/", "Archer Documentation"),
        encoding="utf-8",
    )
    (SITE_DIR / "404.html").write_text(render_404_page(), encoding="utf-8")

    check_built_images(SITE_DIR)
    print(f"Build complete: {SITE_DIR} (latest -> {latest_version})")


def serve_single(lang: str, host: str, port: int) -> None:
    versions = load_versions(REPO_ROOT)
    head_entry = next((v for v in versions if v.get("ref", "HEAD") == "HEAD"), versions[0])
    version_label = head_entry["version"]
    config_path = stage_locale(
        repo_root=REPO_ROOT,
        stage_root=BUILD_DIR,
        lang=lang,
        version_label=version_label,
        site_dir=BUILD_DIR / lang / "site",
        is_latest="latest" in head_entry.get("aliases", []),
        local=True,
    )
    zensical_bin = find_zensical_bin()
    os.chdir(config_path.parent)
    os.execv(
        zensical_bin,
        [zensical_bin, "serve", "-f", config_path.name, "-a", f"{host}:{port}"],
    )


class StaticSiteHandler(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        if code == 404:
            not_found = Path(self.directory) / "404.html"
            if not_found.is_file():
                body = not_found.read_bytes()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
        super().send_error(code, message, explain)


def serve_all(host: str, port: int, skip_build: bool = False) -> None:
    if not skip_build:
        build_all(all_versions=False, skip_pairing=False)
    if not SITE_DIR.is_dir():
        raise FileNotFoundError(f"Built site directory not found: {SITE_DIR}")

    handler = functools.partial(StaticSiteHandler, directory=str(SITE_DIR))
    with http.server.ThreadingHTTPServer((host, port), handler) as server:
        print(f"Serving full multi-language/versioned site at http://{host}:{port}/")
        print("  Root auto-redirect : /")
        print("  Latest Chinese     : /latest/zh/")
        print("  Latest English     : /latest/en/")
        print("  Version manifest   : /versions.json")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Archer bilingual & versioned docs tooling")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("check-pairing", help="Verify zh/en page, anchor, and navigation parity")

    stage_p = sub.add_parser("stage", help="Stage a single locale into .build/<lang>/")
    stage_p.add_argument("--lang", choices=SUPPORTED_LOCALES, default="zh")
    stage_p.add_argument("--local", action="store_true")

    build_p = sub.add_parser("build", help="Build full versioned bilingual site into site/")
    build_p.add_argument("--all-versions", action="store_true")
    build_p.add_argument("--skip-pairing", action="store_true")

    serve_p = sub.add_parser("serve", help="Run live Zensical preview for a single locale")
    serve_p.add_argument("--lang", choices=SUPPORTED_LOCALES, default="zh")
    serve_p.add_argument("--host", default="127.0.0.1")
    serve_p.add_argument("--port", type=int, default=8001)

    serve_all_p = sub.add_parser(
        "serve-all", help="Build and serve full multi-language/versioned site locally"
    )
    serve_all_p.add_argument("--host", default="127.0.0.1")
    serve_all_p.add_argument("--port", type=int, default=8001)
    serve_all_p.add_argument("--no-build", action="store_true")

    args = parser.parse_args()

    if args.command == "check-pairing":
        check_pairing(REPO_ROOT)
    elif args.command == "stage":
        versions = load_versions(REPO_ROOT)
        head_entry = next((v for v in versions if v.get("ref", "HEAD") == "HEAD"), versions[0])
        config_path = stage_locale(
            repo_root=REPO_ROOT,
            stage_root=BUILD_DIR,
            lang=args.lang,
            version_label=head_entry["version"],
            site_dir=BUILD_DIR / args.lang / "site",
            is_latest="latest" in head_entry.get("aliases", []),
            local=args.local,
        )
        print(f"Staged config: {config_path}")
    elif args.command == "build":
        build_all(all_versions=args.all_versions, skip_pairing=args.skip_pairing)
    elif args.command == "serve":
        serve_single(lang=args.lang, host=args.host, port=args.port)
    elif args.command == "serve-all":
        serve_all(host=args.host, port=args.port, skip_build=args.no_build)


if __name__ == "__main__":
    main()
