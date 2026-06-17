---
name: streamlit-modern-design
description: "Expert guidance for building modern, polished Streamlit apps using version 1.57+ patterns. Use for layout, visual design, session state, and performance optimization."
---

# Streamlit Modern Design

This skill provides specialized knowledge for building Streamlit applications with the latest design patterns (Streamlit 1.57+).

## Core Principles

1. **Clean Layout**: Use `st.container(border=True)` for grouping and `st.container(horizontal=True)` for button groups.
2. **Professional Visuals**: Prefer Material Symbols (`:material/icon_name:`) and `st.badge()`.
3. **Optimized Flow**: Use `@st.dialog` for focused tasks and `st.session_state.setdefault()` for state initialization.
4. **Fluid Sizing**: Use `width="stretch"` or `width="content"` instead of `use_container_width`. Use `height="stretch"` for equal-height columns.

## Key References

- **Design Patterns**: See [references/design-patterns.md](references/design-patterns.md) for detailed UI/UX guidance.
- **Layout & Sizing**: See [references/layout.md](references/layout.md) for container and column alignment.
- **Session State**: See [references/state.md](references/state.md) for initialization and callback patterns.

## Quick Start Template

```python
import streamlit as st

st.set_page_config(
    page_title="Modern App",
    page_icon=":material/dashboard:",
    layout="wide"
)

st.logo("assets/logo.png")

# Initialize state
st.session_state.setdefault("data", None)

with st.sidebar:
    st.title("Navigation")
    # Global filters here

st.title("Main Dashboard")

with st.container(border=True):
    st.subheader("Key Metrics")
    cols = st.columns(3)
    cols[0].metric("Sales", "$1.2M", delta="12%")
    cols[1].metric("Users", "45k", delta="-5%")
    cols[2].metric("Conversion", "3.2%", delta="0.5%")

with st.container(horizontal=True):
    if st.button("Refresh Data", icon=":material/refresh:"):
        st.toast("Data refreshed!")
```
