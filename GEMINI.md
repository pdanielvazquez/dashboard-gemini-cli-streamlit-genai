# Project Instructions: Streamlit Development

## Architecture & Conventions
This project follows modern Streamlit design patterns (v1.57+).

### UI/UX Standards
- **Layout**: Use `st.container(border=True)` for grouping and `st.container(horizontal=True)` for button groups.
- **Icons**: Use Material Symbols exclusively via `:material/icon_name:`.
- **Sizing**: Prefer `width="stretch"` and `height="stretch"` for responsive elements.
- **Visuals**: Use `st.logo()`, `st.badge()`, and sentence casing for all labels.
- **Interactions**: Use `@st.dialog` for focused user tasks and `st.toast()` for feedback.

### State Management
- **Initialization**: Always use `st.session_state.setdefault()` at the entry point.
- **Callbacks**: Prefer `on_click` and `on_change` for state mutations to avoid inconsistent reruns.

## Available Skills
The `streamlit-modern-design` skill is installed in this workspace. Use it for expert guidance on layout and visual styling.
