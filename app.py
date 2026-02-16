Python 3.13.4 (tags/v3.13.4:8a526ec, Jun  3 2025, 17:46:04) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import streamlit as st
from textblob import TextBlob
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Sentiment Analytics", layout="wide")

... st.title("📊 AI-Powered Customer Feedback Analytics")
... st.write("Upload a CSV file with customer reviews to analyze sentiment automatically.")
... 
... # Sidebar for manual testing
... st.sidebar.header("Test Single Review")
... user_input = st.sidebar.text_area("Enter a comment:")
... if user_input:
...     score = TextBlob(user_input).sentiment.polarity
...     label = "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"
...     st.sidebar.success(f"Result: {label} (Score: {score:.2f})")
... 
... # File Upload
... uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
... 
... if uploaded_file is not None:
...     df = pd.read_csv(uploaded_file)
...     
...     if 'Review' in df.columns:
...         # AI Logic: Analyzing sentiment
...         df['Polarity'] = df['Review'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
...         df['Sentiment'] = df['Polarity'].apply(lambda x: 'Positive' if x > 0 else 'Negative' if x < 0 else 'Neutral')
... 
...         # Visualizations
...         col1, col2 = st.columns(2)
...         
...         with col1:
...             st.subheader("Sentiment Distribution")
...             fig = px.pie(df, names='Sentiment', hole=0.4, color='Sentiment',
...                          color_discrete_map={'Positive':'#2ecc71','Neutral':'#f1c40f','Negative':'#e74c3c'})
...             st.plotly_chart(fig)
... 
...         with col2:
...             st.subheader("Data Preview")
...             st.dataframe(df[['Review', 'Sentiment']].head(10))
...             
...         st.success("Analysis Complete!")
...     else:
...         st.error("Error: Please ensure your CSV has a column named 'Review'.")
...         
SyntaxError: multiple statements found while compiling a single statement
>>> 
