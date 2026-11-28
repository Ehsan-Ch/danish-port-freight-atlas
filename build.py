import json
from freight import ROOT, experiment


def render():
    template = (ROOT / "explorer.html").read_text(encoding="utf-8")
    report = json.dumps(experiment(), separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")
    if template.count("<!-- REPORT -->") != 1:
        raise ValueError("Expected one data placeholder")
    return template.replace("<!-- REPORT -->", report)


if __name__ == "__main__":
    (ROOT / "index.html").write_text(render(), encoding="utf-8", newline="\n")
