from faceseek_widgets.widgets import clean_ref, render_widget


def test_render_contains_ref_and_attribution():
    html = render_widget("face", "ABC-1")
    assert 'data-ref="ABC-1"' in html
    assert "Powered by" in html and "faceseek.online/face-search" in html


def test_ref_is_cleaned():
    assert clean_ref('x"><script>') == "xscript"
    assert clean_ref("") == "YOURCODE"


def test_unknown_widget():
    try:
        render_widget("nope")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
