import streamlit as st
from scraper import fetch_playstore_reviews
from analysis import analyze_reviews

st.set_page_config(
    page_title="Blinkit AI Discovery Engine",
    layout="wide"
)

st.title("🛒 Blinkit AI Discovery Engine")

st.markdown("""
Analyze **live Blinkit Play Store reviews** using AI to discover
user behavior, shopping habits, trust barriers and cross-category opportunities.
""")

question = st.text_input(
    "Research Question",
    value="Why don't users explore new categories?"
)

review_count = st.slider(
    "Number of Reviews",
    100,
    1000,
    300,
    step=100
)

if st.button("🚀 Analyze Live Reviews"):

    with st.spinner("Fetching live Play Store reviews..."):

        df = fetch_playstore_reviews(review_count)

    st.success(f"Collected {len(df)} live reviews.")

    st.info("""
### AI Discovery Workflow

1. Collect live Blinkit Play Store reviews
2. Clean & filter meaningful reviews
3. Extract recurring themes using AI
4. Group themes into behavioural clusters
5. Validate evidence strength
6. Generate product insights
7. Recommend AI-native opportunities
""")

    col1, col2, col3 = st.columns(3)

    col1.metric("Reviews", len(df))
    col2.metric("Average Rating", round(df["Rating"].mean(), 2))
    col3.metric("1 Star Reviews", len(df[df["Rating"] == 1]))

    with st.expander("Preview Reviews"):
        st.dataframe(df)

    with st.spinner("Running AI Discovery Engine..."):

        report = analyze_reviews(df, question)

    st.markdown(report)

    st.download_button(
        "📥 Download Report",
        report,
        file_name="Blinkit_Discovery_Report.md"
    )