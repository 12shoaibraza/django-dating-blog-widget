"""Widget HTML, kept free of Django imports so it can be tested on its own."""
import re

WIDGETS = {
    "face": {"src": "https://www.faceseek.online/widget.js", "url": "https://www.faceseek.online/face-search", "text": "free reverse face search"},
    "ai": {"src": "https://www.faceseek.online/ai-widget.js", "url": "https://www.faceseek.online/ai-image-detector", "text": "free AI &amp; deepfake detector"},
}
CAPTION_STYLE = "font:12px/1.4 sans-serif;text-align:center;margin:6px 0"


def clean_ref(ref):
    return re.sub(r"[^A-Za-z0-9_-]", "", ref or "") or "YOURCODE"


def render_widget(kind, ref="YOURCODE"):
    if kind not in WIDGETS:
        raise ValueError("unknown widget: " + kind)
    w = WIDGETS[kind]
    return (
        '<script src="%s" data-ref="%s"></script>\n'
        '<p style="%s">Powered by <a href="%s" target="_blank" rel="noopener">FaceSeek</a> &mdash; %s</p>'
        % (w["src"], clean_ref(ref), CAPTION_STYLE, w["url"], w["text"])
    )
