import re
from datetime import datetime
from pathlib import Path

from atlas.llm import normalize_analysis
from atlas.render import IndexEntry, Renderer, RepoPage, build_dot, md_cell
from atlas.store import RepoState, StateStore

ROOT = Path(__file__).resolve().parents[1]


def test_normalize_analysis_cleans_ids_and_relations():
    raw = {
        "summary": "  概要\n です ",
        "features": ["a", "", "b"],
        "tech_stack": ["Python"],
        "components": [
            {"id": "Web Server", "label": "Web", "kind": "service"},
            {"id": "db", "label": "DB", "kind": "unknown"},
            {"id": "db", "label": "dup", "kind": "storage"},
        ],
        "relations": [
            {"source": "web server", "target": "db", "label": "保存"},
            {"source": "web_server", "target": "ghost", "label": "x"},
        ],
    }
    out = normalize_analysis(raw)
    assert out["summary"] == "概要 です"
    assert out["features"] == ["a", "b"]
    assert [c["id"] for c in out["components"]] == ["web_server", "db"]
    assert out["components"][1]["kind"] == "service"
    assert out["relations"] == [{"source": "web_server", "target": "db", "label": "保存"}]


def test_build_dot_escapes_labels():
    dot = build_dot({"components": [{"id": "a", "label": 'x"y', "kind": "user"}], "relations": []})
    assert 'label="x\\"y"' in dot


def test_md_cell_escapes():
    assert md_cell("a|b\nc<script>") == "a\\|b c&lt;script&gt;"


def test_render_pages():
    r = Renderer(ROOT / "templates")
    index = r.index(
        "owner",
        [IndexEntry("demo", "説明|です", "2026-10-21", "2026-10-20 機能追加", public=False, archived=True)],
        datetime(2026, 10, 21, 8, 0),
    )
    assert "| [demo](repos/demo/) 🔒 🗄️ | 説明\\|です | 2026-10-21 | 2026-10-20 機能追加 |" in index
    page = RepoPage("demo", "summary", "概要", ["f1"], ["Python"], False, "2026-10-21", "なし", None, False, False)
    md = r.repo_page(page)
    assert "## 概要" in md and "主な機能" not in md and "GitHub:" not in md
    full = RepoPage("demo", "full", "概要", ["f1"], ["Python"], True, "2026-10-21", "なし",
                    "https://github.com/o/demo", True, False)
    md = r.repo_page(full)
    assert "- f1" in md and "architecture.svg" in md and "https://github.com/o/demo" in md


def test_store_migrate_and_roundtrip(tmp_path):
    store = StateStore(tmp_path / "s.db", ROOT / "migrations")
    assert store.migrate() == ["0001_init", "0002_attempts", "0003_screenshot_notices"]
    assert store.migrate() == []
    store.save(RepoState("demo", "abc", "full", "1", {"summary": "x"}, "pr:1", "line"))
    got = store.get("demo")
    assert got.analysis == {"summary": "x"} and got.last_merged_key == "pr:1"
    store.delete("demo")
    assert store.get("demo") is None


def test_store_attempts(tmp_path):
    store = StateStore(tmp_path / "s.db", ROOT / "migrations")
    store.migrate()
    store.record_attempt("demo", ok=False)
    store.record_attempt("demo", ok=False)
    assert store.attempts()["demo"][0] == 2
    store.record_attempt("demo", ok=True)
    assert store.attempts()["demo"][0] == 0


def test_choose_model_keeps_configured():
    from atlas.llm import choose_model
    assert choose_model("local-llm", ["local-llm:latest", "x:1"], [], ()) == "local-llm"


def test_choose_model_prefers_fallback_then_loaded_then_first():
    from atlas.llm import choose_model
    avail = ["a:1", "b:1", "local-llm:latest"]
    assert choose_model("old:latest", avail, ["b:1"], ("local-llm:latest",)) == "local-llm:latest"
    assert choose_model("old:latest", avail, ["b:1"], ("gone:1",)) == "b:1"
    assert choose_model("old:latest", avail, [], ()) == "a:1"
    assert choose_model("old:latest", [], [], ()) is None


def test_ensure_model_switches_and_retries_on_404(monkeypatch, tmp_path):
    import json as _json
    from atlas import llm as llm_mod

    class Resp:
        def __init__(self, code, body):
            self.status_code, self._body = code, body

        def json(self):
            return self._body

        def raise_for_status(self):
            pass

    posted = []

    def fake_get(url, timeout):
        if url.endswith("/api/tags"):
            return Resp(200, {"models": [{"name": "new:latest"}]})
        return Resp(200, {"models": [{"name": "new:latest"}]})

    def fake_post(url, json, timeout):
        posted.append(json["model"])
        if json["model"] != "new:latest":
            return Resp(404, {"error": "model not found"})
        return Resp(200, {"message": {"content": _json.dumps({"line": "ok"})}})

    monkeypatch.setattr(llm_mod.requests, "get", fake_get)
    monkeypatch.setattr(llm_mod.requests, "post", fake_post)
    (tmp_path / "merge_line.txt").write_text("sys", encoding="utf-8")
    client = llm_mod.OllamaClient("http://o", "old:latest", 10, 1024, True, tmp_path)
    assert client.summarize_merge("r", "t", "b") == "ok"
    assert posted == ["old:latest", "new:latest"] and client.model == "new:latest"


def test_wide_diagram_is_drawn_vertically():
    def chain(n):
        return {
            "components": [{"id": f"c{i}", "label": f"長い名前の構成要素 {i}", "kind": "service"} for i in range(n)],
            "relations": [{"source": f"c{i}", "target": f"c{i + 1}", "label": "処理を渡す"} for i in range(n - 1)],
        }

    def size(svg):
        m = re.search(r'<svg width="(\d+)pt" height="(\d+)pt"', svg)
        return int(m.group(1)), int(m.group(2))

    renderer = Renderer(ROOT / "templates")
    width, height = size(renderer.diagram_svg(chain(3)))
    assert width > height
    width, height = size(renderer.diagram_svg(chain(10)))
    assert width < 950 and height > width
