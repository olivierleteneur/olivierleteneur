import base64
import json
import os
import re
import stat
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import build

PROJECT_LINKS = (
    "infra-python-gitToolbox",
    "products-application-hydratation",
    "products-module-MMM-Compliments_ResponsibleDigital",
    "q=infra-template",
)


def referenced_assets(readme):
    return re.findall(r'(?:src|srcset)="(profile/design/[^"]+)"', readme)


@pytest.mark.parametrize("variant", build.VARIANTS)
def test_plan_stays_under_the_write_cap(variant):
    files = build.plan(variant)
    assert files, "a variant plans at least one image"
    assert len(files) == len(set(files))
    assert len(files) + 1 <= build.MAX_WRITES


def test_plan_covers_languages_themes_and_phone():
    files = build.plan("mix")
    for lang in ("fr", "en"):
        for end in ("light.svg", "dark.svg", "light-mobile.svg", "dark-mobile.svg"):
            assert f"profile/design/hero-{lang}-{end}" in files


@pytest.mark.parametrize("variant", build.VARIANTS)
def test_readme_references_exactly_the_planned_images(variant):
    readme = build.compose_readme(variant)
    assert readme.startswith(build.MARKER)
    assert sorted(set(referenced_assets(readme))) == sorted(build.plan(variant))


@pytest.mark.parametrize("variant", build.VARIANTS)
def test_readme_is_bilingual_accessible_and_linked(variant):
    readme = build.compose_readme(variant)
    for anchor in ('<a name="francais"></a>', '<a name="english"></a>', 'href="#english"', 'href="#francais"'):
        assert anchor in readme
    images = re.findall(r"<img [^>]+>", readme)
    assert images
    assert all(re.search(r'alt="[^"]{4,}"', image) for image in images)
    for link in PROJECT_LINKS:
        assert link in readme
    assert "https://www.linkedin.com/in/olivier-leteneur" in readme


def test_write_refuses_more_files_than_the_cap(tmp_path):
    files = {f"profile/design/{i}.svg": "<svg/>" for i in range(build.MAX_WRITES + 1)}
    with pytest.raises(build.BuildError):
        build.write_all(tmp_path, files)
    assert list(tmp_path.iterdir()) == []


def test_write_keeps_the_old_file_when_replacing_fails(tmp_path, monkeypatch):
    target = tmp_path / "a.svg"
    target.write_text("Ada", encoding="utf-8")

    def full_disk(*_):
        raise OSError("No space left on device")

    monkeypatch.setattr(os, "replace", full_disk)
    with pytest.raises(OSError):
        build.write_all(tmp_path, {"a.svg": "Grace"})
    assert target.read_text(encoding="utf-8") == "Ada"
    assert [p.name for p in tmp_path.iterdir()] == ["a.svg"]


def test_write_protects_a_hand_written_readme(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("# Ada\n", encoding="utf-8")
    with pytest.raises(build.BuildError):
        build.write_all(tmp_path, {"README.md": "new", "profile/design/a.svg": "<svg/>"})
    assert readme.read_text(encoding="utf-8") == "# Ada\n"
    assert not (tmp_path / "profile").exists()
    build.write_all(tmp_path, {"README.md": build.MARKER + "\n"}, force=True)
    build.write_all(tmp_path, {"README.md": build.MARKER + "\nagain\n"})
    assert "again" in readme.read_text(encoding="utf-8")


def test_dry_run_lists_the_files_and_writes_nothing(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("CHROME", "/nonexistent/chrome")
    assert build.main(["--variant", "mix", "--out", str(tmp_path), "--dry-run"]) == 0
    printed = capsys.readouterr().out
    assert "profile/design/hero-fr-light.svg" in printed
    assert "README.md" in printed
    assert list(tmp_path.iterdir()) == []


def test_missing_browser_is_reported():
    with pytest.raises(build.BuildError, match="not found"):
        build.run_chrome([], chrome="/nonexistent/chrome")


def test_a_hanging_browser_is_stopped(tmp_path):
    fake = tmp_path / "chrome"
    fake.write_text("#!/bin/sh\nexec sleep 20\n", encoding="utf-8")
    fake.chmod(fake.stat().st_mode | stat.S_IXUSR)
    start = time.monotonic()
    with pytest.raises(build.BuildError, match="did not answer"):
        build.run_chrome([], chrome=str(fake), timeout=1)
    assert time.monotonic() - start < 10


def dom_with(data):
    return f'<html data-svg="{base64.b64encode(json.dumps(data).encode()).decode()}"></html>'


@pytest.mark.parametrize("dom", ["", "<html></html>", dom_with({}), dom_with({"a.svg": {"body": ""}})])
def test_empty_browser_output_is_refused(dom):
    with pytest.raises(build.BuildError):
        build.extract(dom, ["a.svg"])


@pytest.mark.skipif(not Path(build.__dict__.get("CHROME", "")).is_file(), reason="Chrome is not installed")
def test_real_build_produces_self_contained_images(tmp_path):
    assert build.main(["--variant", "mix", "--out", str(tmp_path)]) == 0
    texts = {}
    for name in build.plan("mix"):
        path = tmp_path / name
        source = path.read_text(encoding="utf-8")
        root = ET.fromstring(source)
        assert path.stat().st_size < 200_000, name
        assert "<script" not in source and "foreignObject" not in source
        assert not re.search(r'(?:href|src)="http|url\((?!data:)', source), name
        texts[name] = " ".join("".join(node.itertext()) for node in root.iter("{http://www.w3.org/2000/svg}text"))
    assert "121 tests" in texts["profile/design/card-git-toolbox-fr-light.svg"]
    assert "Olivier Leteneur" in texts["profile/design/hero-fr-dark-mobile.svg"]
    assert "Responsible digital" in texts["profile/design/map-en-light.svg"]
