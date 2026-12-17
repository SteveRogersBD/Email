"""Local text inputs that update Streamlit while the user types."""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


_input = components.declare_component(
    "live_editor", path=str(Path(__file__).parent / "live_editor")
)


def _resolve_live_value(key: str, fallback: str) -> str:
    """Prefer the widget's committed session value so reruns never echo stale text."""
    stored = st.session_state.get(key)
    return stored if isinstance(stored, str) else fallback


def live_text(label: str, value: str, *, key: str, multiline: bool = False) -> str:
    current = _resolve_live_value(key, value)
    return _input(
        label=label, value=current, multiline=multiline,
        key=key, default=value,
    )
