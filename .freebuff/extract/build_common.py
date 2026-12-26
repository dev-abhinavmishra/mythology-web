"""Shared pieces for the page builders."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ASSETS = HERE / "assets"


def asset(name):
    return (ASSETS / name).read_text(encoding="utf-8")


def load_data():
    final = json.loads((ROOT / "final.json").read_text(encoding="utf-8"))
    links = json.loads((ROOT / "links.json").read_text(encoding="utf-8"))
    return final, links


def js_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def data_script(final, links, myths=None):
    out = ("<script>window.FINAL=" + js_json(final) + ";</script>\n"
           "<script>window.LINKS=" + js_json(links) + ";</script>\n")
    if myths is not None:
        out += "<script>window.MYTHS=" + js_json(myths) + ";</script>\n"
    return out


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))
