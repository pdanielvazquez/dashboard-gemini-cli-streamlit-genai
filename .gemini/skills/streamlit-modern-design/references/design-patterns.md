# Modern Streamlit Design Patterns

## Visual Polish
- **Icons**: Use `:material/icon_name:` for consistent, professional icons.
- **Badges**: Use `st.badge("Label", color="green")` for status indicators.
- **Casing**: Use **Sentence casing** for all labels and titles.
- **Spacing**: Avoid `st.divider()`. Use `st.space("small"|"medium"|"large")` if needed.
- **Info**: Prefer `st.caption` over `st.info` for secondary information.

## Layout Best Practices
- **Sidebar**: Reserved for navigation and global filters.
- **Containers**:
    - `border=True`: Use for grouping related elements (KPI cards).
    - `horizontal=True`: Perfect for button groups and small inline widgets.
    - `horizontal_alignment`: Options: `"left"`, `"center"`, `"right"`, `"distribute"`.
    - `vertical_alignment`: Options: `"top"`, `"center"`, `"bottom"`.
- **Sizing**:
    - `width="stretch"`: Fills available width (default in 1.57+).
    - `width="content"`: Shrinks to content.
    - `height="stretch"`: Useful for making elements in columns match height.

## Interaction & Flow
- **Dialogs**: Use `@st.dialog` for confirmation or settings.
- **Toasts**: Use `st.toast` for temporary success/info messages.
- **Spinners**: Use `with st.spinner("Loading...")` for long operations.
