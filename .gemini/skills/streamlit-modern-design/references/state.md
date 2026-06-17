# Session State Best Practices

## Initialization
Always initialize state variables at the top of your script.

```python
st.session_state.setdefault("logged_in", False)
st.session_state.setdefault("user_data", {})
```

## Callbacks
Use callbacks to handle logic *before* the script reruns.

```python
def login_user(username):
    st.session_state.logged_in = True
    st.session_state.user_data = {"name": username}

st.button("Login", on_click=login_user, args=("Jane Doe",))
```

## Widget Sync
Leverage the `key` parameter to automatically sync widget values with session state.

```python
st.text_input("Search", key="search_query")
# Access via st.session_state.search_query
```
