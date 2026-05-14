import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page config
st.set_page_config(
    page_title="Crypto AML Detection System",
    page_icon="🔍",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    risk_df = pd.read_csv(r'c:\Users\nicole\OneDrive\Apps\New folder\data\risk_scores.csv')
    return risk_df

df = load_data()

# Header
st.title("🔍 Crypto Transaction AML Detection System")
st.markdown("Real-time suspicious transaction monitoring powered by Random Forest + Isolation Forest")
st.divider()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Transactions", f"{len(df):,}")
with col2:
    high_risk = (df['risk_level'] == 'HIGH').sum()
    st.metric("High Risk Alerts", f"{high_risk:,}", delta="Requires Investigation")
with col3:
    illicit = (df['true_label'] == 'illicit').sum()
    st.metric("Confirmed Illicit", f"{illicit:,}")
with col4:
    precision = df[df['risk_level'] == 'HIGH']['true_label'].eq('illicit').mean()
    st.metric("Alert Precision", f"{precision:.1%}")

st.divider()

# Charts
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Risk Level Distribution")
    risk_counts = df['risk_level'].value_counts().reset_index()
    fig1 = px.pie(risk_counts, values='count', names='risk_level',
                  color='risk_level',
                  color_discrete_map={'HIGH': '#e74c3c', 'MEDIUM': '#f39c12', 'LOW': '#2ecc71'})
    st.plotly_chart(fig1, use_container_width=True)

with col_right:
    st.subheader("Risk Score Distribution")
    fig2 = px.histogram(df, x='risk_score', color='true_label',
                        color_discrete_map={'illicit': '#e74c3c', 'licit': '#2ecc71'},
                        nbins=50, barmode='overlay', opacity=0.7)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Transaction table
st.subheader("🚨 High Risk Transactions")
high_risk_df = df[df['risk_level'] == 'HIGH'].sort_values('risk_score', ascending=False)

st.dataframe(
    high_risk_df[['txId', 'true_label', 'risk_score', 'risk_level']].head(50),
    use_container_width=True
)