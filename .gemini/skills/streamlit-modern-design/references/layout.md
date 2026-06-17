# Streamlit Layout & Sizing

## Columns
Avoid more than 4 columns. Use `vertical_alignment="center"` to align elements within columns.

```python
cols = st.columns(3, vertical_alignment="center")
with cols[0]:
    st.image("logo.png")
with cols[1]:
    st.header("App Name")
```

## Advanced Containers
Use `st.container` with `border=True` to create card-like structures.

```python
with st.container(border=True):
    st.subheader("Card Title")
    st.write("Content inside a bordered box.")
```

## Sizing
Streamlit 1.57+ introduces granular control over width and height.

- `height="stretch"`: Makes a container stretch to match its neighbors in a row.
- `width="content"`: Makes a container wrap its content tightly.
