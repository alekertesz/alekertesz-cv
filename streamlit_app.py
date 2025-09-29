# streamlit_app.py
import streamlit as st
from datetime import date
import base64, itertools, textwrap

st.set_page_config(
    page_title="Alessandra Kertesz – Interactive CV",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed")

# ---------- CSS ----------
st.markdown("""
<style>
    .headshot{border-radius:50%; width:220px; margin-top:-80px;}
    .section{padding:1rem 0rem;}
    .role{color:#6c757d; font-weight:400;}
    .big{font-size:1.2rem;}
    .tag{background:#e0e7ff; color:#4f46e5; padding:4px 10px; border-radius:12px; margin:3px;}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
col1, col2 = st.columns([1, 2])
with col1:
    st.image("https://lh3.googleusercontent.com/d/1z5rL8YvN6y4qVw8yqR7oLqF9sK3yZ2pQqQ", use_column_width=True)  # head-shot
with col2:
    st.title("Alessandra Kertesz")
    st.markdown('<p class="role big">BI Analyst · Data Storyteller · Marketing-Ops Alchemist</p>', unsafe_allow_html=True)
    st.write("São Paulo, Brazil  ·  5+ years turning messy data into board-room stories")
    pdf = "https://drive.google.com/file/d/1YOUR_CV_ID/view"  # swap for real link
    st.markdown(f"[![resume](https://img.shields.io/badge/📄-Download_CV-blue)]({pdf})")

# ---------- PHOTO GALLERY ----------
st.subheader("Gallery")
pics = [
    "https://lh3.googleusercontent.com/d/1z5rL8YvN6y4qVw8yqR7oLqF9sK3yZ2pQqQ",
    "https://lh3.googleusercontent.com/d/1aBcDeFgH2iJkLm3nOp4qR5sT6uV7wX8yY",
    "https://lh3.googleusercontent.com/d/1qWeRtYuIo3pAs4dF5gH6jKl7mNo8pQr9S"
]
cols = st.columns(len(pics))
for c, p in zip(cols, pics):
    c.image(p, use_column_width=True)

# ---------- INTERACTIVE TIMELINE ----------
st.header("Career Timeline")
timeline = {
    "2023–now": ("BI Analyst @ B2B SaaS scale-up", "Built 30+ Looker Studio dashboards, automated GA4→BigQuery pipelines"),
    "2021–2023": ("Marketing Analyst @ Tech-startup", "Cut CAC 28 % via MMM, launched A/B testing program"),
    "2019–2021": ("Digital Strategist @ Agency", "Managed R$ 5 M Google-Ads budget, 4× ROAS")
}
for when, (role, desc) in timeline.items():
    with st.expander(f"**{when}** – {role}"):
        st.write(desc)

# ---------- SKILLS CLOUD ----------
st.header("Skills")
skills = ["SQL", "Python", "dbt", "BigQuery", "Looker Studio", "Power BI", "GA4", "Google Ads", "HubSpot", "A/B Testing", "LTV/CAC", "SEO", "Streamlit"]
st.write(" ".join([f'<span class="tag">{s}</span>' for s in skills]), unsafe_allow_html=True)

# ---------- PROJECT CARDS ----------
st.header("Projects")
projects = [
    {"name": "GA4-BigQuery SQL Kit", "icon": "🧬", "desc": "Re-usable SQL to compute LTV, CAC, payback", "github": "https://github.com/alekertesz/ga4-bigquery-ltv"},
    {"name": "Marketing-Mix Simulator", "icon": "🎯", "desc": "Streamlit app that optimises budget allocation", "app": "https://share.streamlit.io/alekertesz/mix-model/main"}
]
cols = st.columns(len(projects))
for c, p in zip(cols, projects):
    c.subheader(f"{p['icon']} {p['name']}")
    c.write(p["desc"])
    if "github" in p:
        c.markdown(f"[GitHub]({p['github']})")
    if "app" in p:
        c.markdown(f"[Live App]({p['app']})")

# ---------- FUN FACT ----------
with st.expander("Fun fact"):
    st.write("I once built a dashboard while on a plane—and the client approved it before landing ✈️")

# ---------- CONTACT ----------
st.header("Let’s connect")
c1, c2 = st.columns(2)
c1.markdown("[🌐 LinkedIn](https://www.linkedin.com/in/alekertesz/)")
c2.markdown("[🐙 GitHub](https://github.com/alekertesz)")

# ---------- FOOTER ----------
st.markdown("---")
st.caption("Last updated: "+str(date.today()))
