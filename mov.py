import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="CineSense Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------
# SENTIMENT FUNCTION
# ---------------------------

def analyze_sentiment(review):
    score = TextBlob(str(review)).sentiment.polarity

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, score


# ---------------------------
# HEADER
# ---------------------------

st.title("🎬 CineSense")
st.subheader("AI-Powered Movie Review Analytics Dashboard")

st.markdown("---")

# ---------------------------
# FILE UPLOAD
# ---------------------------

uploaded_file = st.file_uploader(
    "Upload IMDb Dataset CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # Detect review column
    possible_columns = ["review", "Review"]

    review_column = None

    for col in possible_columns:
        if col in df.columns:
            review_column = col
            break

    if review_column is None:
        st.error("No review column found.")
        st.stop()

    # ---------------------------
    # SENTIMENT ANALYSIS
    # ---------------------------

    sentiments = []
    scores = []

    for review in df[review_column]:
        sentiment, score = analyze_sentiment(review)
        sentiments.append(sentiment)
        scores.append(score)

    df["Sentiment"] = sentiments
    df["Score"] = scores

    # ---------------------------
    # KPI SECTION
    # ---------------------------

    total_reviews = len(df)

    positive = len(df[df["Sentiment"] == "Positive"])
    negative = len(df[df["Sentiment"] == "Negative"])
    neutral = len(df[df["Sentiment"] == "Neutral"])

    avg_score = round(df["Score"].mean(), 2)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📄 Total Reviews", total_reviews)
    col2.metric("😊 Positive", positive)
    col3.metric("😡 Negative", negative)
    col4.metric("📊 Avg Score", avg_score)

    st.markdown("---")

    # ---------------------------
    # CHARTS
    # ---------------------------

    chart_col1, chart_col2 = st.columns(2)

    counts = df["Sentiment"].value_counts()

    with chart_col1:

        pie_fig = px.pie(
            values=counts.values,
            names=counts.index,
            title="Sentiment Distribution"
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    with chart_col2:

        bar_fig = px.bar(
            x=counts.index,
            y=counts.values,
            title="Review Count by Sentiment",
            labels={
                "x": "Sentiment",
                "y": "Reviews"
            }
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    st.markdown("---")

    # ---------------------------
    # BEST & WORST REVIEW
    # ---------------------------

    best_review = df.loc[df["Score"].idxmax()]
    worst_review = df.loc[df["Score"].idxmin()]

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🏆 Most Positive Review")
        st.success(best_review[review_column])

        st.write(
            f"Sentiment Score: {round(best_review['Score'],2)}"
        )

    with col2:
        st.subheader("💀 Most Negative Review")
        st.error(worst_review[review_column])

        st.write(
            f"Sentiment Score: {round(worst_review['Score'],2)}"
        )

    st.markdown("---")

    # ---------------------------
    # WORD CLOUD
    # ---------------------------

    st.subheader("☁️ Positive Review Word Cloud")

    positive_text = " ".join(
        df[df["Sentiment"] == "Positive"][review_column].astype(str)
    )

    if positive_text.strip():

        wordcloud = WordCloud(
            width=1000,
            height=500,
            background_color="white"
        ).generate(positive_text)

        fig, ax = plt.subplots(figsize=(12, 6))

        ax.imshow(wordcloud)

        ax.axis("off")

        st.pyplot(fig)

    st.markdown("---")

    # ---------------------------
    # SEARCH REVIEWS
    # ---------------------------

    st.subheader("🔍 Search Reviews")

    search = st.text_input(
        "Enter keyword"
    )

    if search:

        filtered = df[
            df[review_column]
            .astype(str)
            .str.contains(search, case=False)
        ]

        st.dataframe(filtered)

    st.markdown("---")

    # ---------------------------
    # DOWNLOAD RESULTS
    # ---------------------------

    st.subheader("📥 Download Results")

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Sentiment Results CSV",
        data=csv,
        file_name="sentiment_results.csv",
        mime="text/csv"
    )

else:
    st.info(
        "Upload a CSV file containing a review column to begin analysis."
    )



    #pip install streamlit pandas textblob plotly wordcloud matplotlib
    #python -m textblob.download_corpora
    #streamlit run mov.py
