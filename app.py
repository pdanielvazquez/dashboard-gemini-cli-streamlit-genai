import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuración de la página
st.set_page_config(
    page_title="Bank Churn Analysis Dashboard",
    page_icon=":material/analytics:",
    layout="wide"
)

# Estilo personalizado
st.markdown("""
    <style>
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #FFF2D0;
    }
    </style>
    """, unsafe_allow_html=True)

# Carga de datos
@st.cache_data
def load_data():
    df = pd.read_csv('Bank_Churn.csv')
    # Convertir algunas columnas para mejor visualización
    df['Churn_Label'] = df['Exited'].map({1: 'Exited', 0: 'Stayed'})
    df['HasCrCard_Label'] = df['HasCrCard'].map({1: 'Yes', 0: 'No'})
    df['IsActiveMember_Label'] = df['IsActiveMember'].map({1: 'Active', 0: 'Inactive'})
    return df

df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.header(":material/filter_alt: Global Filters")
countries = st.sidebar.multiselect(
    "Select Geography",
    options=df['Geography'].unique(),
    default=df['Geography'].unique()
)

genders = st.sidebar.multiselect(
    "Select Gender",
    options=df['Gender'].unique(),
    default=df['Gender'].unique()
)

age_range = st.sidebar.slider(
    "Select Age Range",
    min_value=int(df['Age'].min()),
    max_value=int(df['Age'].max()),
    value=(int(df['Age'].min()), int(df['Age'].max()))
)

# Filtrado de datos global
mask = (df['Geography'].isin(countries)) & \
       (df['Gender'].isin(genders)) & \
       (df['Age'].between(age_range[0], age_range[1]))
filtered_df = df[mask]

# --- MAIN CONTENT ---
st.title(":material/account_balance: Bank Customer Churn Dashboard")
st.markdown("Análisis interactivo de retención de clientes basado en factores demográficos y financieros.")

# KPIs Row
with st.container(border=True):
    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

    with kpi1:
        st.metric("Total Customers", f"{len(filtered_df):,}")
    with kpi2:
        churn_rate = (filtered_df['Exited'].mean() * 100)
        st.metric("Churn Rate", f"{churn_rate:.1f}%")
    with kpi3:
        st.metric("Avg Credit Score", f"{filtered_df['CreditScore'].mean():.0f}")
    with kpi4:
        st.metric("Avg Balance", f"${filtered_df['Balance'].mean():,.2f}")
    with kpi5:
        active_ratio = (filtered_df['IsActiveMember'].mean() * 100)
        st.metric("Active Members", f"{active_ratio:.1f}%")

# Charts Rows
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("Churn by Geography")
        geo_churn = filtered_df.groupby(['Geography', 'Churn_Label']).size().reset_index(name='Count')
        fig_geo = px.bar(geo_churn, x='Geography', y='Count', color='Churn_Label', 
                         barmode='group', color_discrete_map={'Exited': '#E36A6A', 'Stayed': '#FFB2B2'})
        st.plotly_chart(fig_geo, width='stretch')

with col2:
    with st.container(border=True):
        st.subheader("Churn by Age Group")
        fig_age = px.histogram(filtered_df, x="Age", color="Churn_Label", 
                               nbins=20, barmode='overlay',
                               color_discrete_map={'Exited': '#E36A6A', 'Stayed': '#FFB2B2'})
        st.plotly_chart(fig_age, width='stretch')

col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.subheader("Number of Products vs Churn")
        prod_churn = filtered_df.groupby(['NumOfProducts', 'Churn_Label']).size().reset_index(name='Count')
        fig_prod = px.bar(prod_churn, x='NumOfProducts', y='Count', color='Churn_Label',
                          color_discrete_map={'Exited': '#E36A6A', 'Stayed': '#FFB2B2'})
        st.plotly_chart(fig_prod, width='stretch')

with col4:
    with st.container(border=True):
        st.subheader("Balance vs Credit Score")
        fig_scatter = px.scatter(filtered_df, x="CreditScore", y="Balance", color="Churn_Label",
                                 opacity=0.5, color_discrete_map={'Exited': '#E36A6A', 'Stayed': '#FFB2B2'})
        st.plotly_chart(fig_scatter, width='stretch')

# --- CUSTOMER DETAILS SECTION ---
st.header(":material/search: Customer Detail Explorer")

# Specific Filters for the Table
t_col1, t_col2, t_col3 = st.columns(3)

with t_col1:
    search_surname = st.text_input("Search by Surname")
with t_col2:
    churn_filter = st.selectbox("Filter by Churn Status", options=["All", "Stayed", "Exited"])
with t_col3:
    score_range = st.slider("Credit Score Filter", 300, 850, (300, 850))

# Apply Table Filters
table_df = filtered_df.copy()

if search_surname:
    table_df = table_df[table_df['Surname'].str.contains(search_surname, case=False, na=False)]

if churn_filter != "All":
    table_df = table_df[table_df['Churn_Label'] == churn_filter]

table_df = table_df[table_df['CreditScore'].between(score_range[0], score_range[1])]

# Select columns to display
display_cols = ['CustomerId', 'Surname', 'CreditScore', 'Geography', 'Gender', 'Age', 
                'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard_Label', 
                'IsActiveMember_Label', 'EstimatedSalary', 'Churn_Label']

st.dataframe(table_df[display_cols], width='stretch', hide_index=True)

st.caption(f"Showing {len(table_df)} records after table-specific filtering.")

# Download Button
csv = table_df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name='filtered_bank_churn_data.csv',
    mime='text/csv',
    icon=":material/download:"
)
