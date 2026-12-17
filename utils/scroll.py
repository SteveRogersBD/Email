"""Browser scroll helpers for Streamlit pages."""

from __future__ import annotations

import streamlit.components.v1 as components


def build_scroll_to_top_html(nonce: int | str = 0) -> str:
    """Return an HTML script snippet that scrolls the parent page to the top."""
    return f"""<!-- scroll-top:{nonce} -->
<script>
(function () {{
  function scrollContainer(el) {{
    if (!el) return;
    if (typeof el.scrollTo === "function") {{
      el.scrollTo({{ top: 0, behavior: "smooth" }});
    }} else {{
      el.scrollTop = 0;
    }}
  }}
  function scrollTop() {{
    const parentWin = window.parent;
    const doc = parentWin.document;
    if (typeof parentWin.scrollTo === "function") {{
      parentWin.scrollTo({{ top: 0, behavior: "smooth" }});
    }}
    const targets = new Set([
      doc.documentElement,
      doc.body,
      ...doc.querySelectorAll('[data-testid="stMain"], [data-testid="stAppViewContainer"], section.main'),
    ]);
    for (const el of doc.querySelectorAll("*")) {{
      if (el.scrollTop > 0) targets.add(el);
    }}
    targets.forEach(scrollContainer);
  }}
  scrollTop();
  setTimeout(scrollTop, 60);
}})();
</script>
"""


def scroll_to_top(nonce: int | str = 0) -> None:
    """Inject a hidden script frame that scrolls the Streamlit page to the top."""
    components.html(build_scroll_to_top_html(nonce), height=0)
