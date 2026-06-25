# 🎬 CineSense: AI-Powered Movie Review Analytics Dashboard

## Overview

CineSense is an interactive Streamlit dashboard that analyzes movie reviews using Natural Language Processing (NLP). The application classifies reviews as Positive, Negative, or Neutral and provides visual insights through charts, sentiment scores, and word clouds.

This project demonstrates practical applications of AI, sentiment analysis, data visualization, and dashboard development using Python.

---

## Features

### 📊 Sentiment Analysis

* Analyze movie reviews using TextBlob.
* Calculate sentiment polarity scores.
* Classify reviews as:

  * Positive 😊
  * Negative 😡
  * Neutral 😐

### 📈 Interactive Dashboard

* Total Reviews Count
* Positive Reviews Count
* Negative Reviews Count
* Average Sentiment Score

### 🥧 Sentiment Distribution

* Interactive Pie Chart
* Bar Chart Visualization

### 🏆 Review Highlights

* Most Positive Review
* Most Negative Review

### ☁️ Word Cloud

* Displays frequently used words from positive reviews.

### 🔍 Search Reviews

* Search reviews by keyword.

### 📥 Export Results

* Download analyzed results as a CSV file.

---

## Technologies Used

* Python
* Streamlit
* Pandas
* TextBlob
* Plotly
* Matplotlib
* WordCloud

---

## Project Structure

```text
cine-sense/
│
├── mov.py
├── requirements.txt
├── README.md
├── sample_reviews.csv
└── screenshots/
```

---

## Installation

Clone the repository:

```bash
git clone <your-github-repository-link>
```

Navigate to the project folder:

```bash
cd cine-sense
```

Install dependencies:

```bash
pip install streamlit pandas textblob plotly wordcloud matplotlib
```

Download TextBlob corpora:

```bash
python -m textblob.download_corpora
```

---

## Running the Application

Start the Streamlit dashboard:

```bash
streamlit run mov.py
```

Open your browser and visit:

```text
http://localhost:8501
```

---

## Dataset Format

Upload a CSV file containing a review column.

Example:

```csv
review
This movie was amazing
Worst movie ever
The acting was brilliant
The plot was boring
```

---

## Sample Dashboard Insights

* Review Sentiment Distribution
* Audience Sentiment Trends
* Positive vs Negative Review Ratio
* Most Positive Review
* Most Negative Review
* Frequent Keywords

---

## Future Enhancements

* Machine Learning-based sentiment classification
* IMDb rating prediction
* Review recommendation engine
* Genre-wise sentiment analysis
* User authentication
* Dashboard deployment on Streamlit Cloud

---

## Learning Outcomes

Through this project, I learned:

* Natural Language Processing (NLP)
* Sentiment Analysis
* Data Visualization
* Interactive Dashboard Development
* Streamlit Application Development
* Data Processing using Pandas
* Git and GitHub Project Management

---

## Author

Abirami Muthukumar

---

## License

This project is developed for educational and portfolio purposes.
