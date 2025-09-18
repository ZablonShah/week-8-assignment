import pandas as pd
df = pd.read_csv("metadata.csv")

print(df.shape)      # Dimensions
print(df.info())     # Data types
print(df.head())     # Preview
print(df.isnull().sum())  # Missing values
print(df.describe()) # Stats for numeric cols

# Drop rows missing abstracts or publication dates
df_clean = df.dropna(subset=["publish_time", "abstract"])

df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")
df_clean["year"] = df_clean["publish_time"].dt.year

df_clean["abstract_word_count"] = df_clean["abstract"].apply(lambda x: len(str(x).split()))

year_counts = df_clean["year"].value_counts().sort_index()

top_journals = df_clean["journal"].value_counts().head(10)

from collections import Counter
words = " ".join(df_clean["title"].dropna().astype(str)).lower().split()
common_words = Counter(words).most_common(20)

import matplotlib.pyplot as plt

# Publications over time
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.show()

# Journals
top_journals.plot(kind="bar")
plt.title("Top Journals")
plt.show()

# Word cloud
from wordcloud import WordCloud
wordcloud = WordCloud(width=800, height=400).generate(" ".join(words))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.show()

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("metadata.csv")
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Interactive widget
year_range = st.slider("Select year range", 2018, 2023, (2020, 2021))
df_filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Visualization: Publications per year
year_counts = df_filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
st.pyplot(fig)

# Show sample data
st.dataframe(df_filtered.head())

streamlit run app.py

