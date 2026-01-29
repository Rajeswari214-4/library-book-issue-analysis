import pandas as pd
import streamlit as st
import plotly.express as px
st.set_page_config(
    page_title="Library Book Issue Analysis",
    layout="wide"
)
df = pd.read_csv("library_book_issues_150.csv")

df["Issue_Date"] = pd.to_datetime(df["Issue_Date"])
df["Return_Date"] = pd.to_datetime(df["Return_Date"])
df["Issue_Month"] = df["Issue_Date"].dt.month_name()
df["Issue_Duration"] = (df["Return_Date"] - df["Issue_Date"]).dt.days
st.sidebar.title(" Navigation")

section = st.sidebar.radio(
    "Go to",
    [
        " Overview",
        " Book Analysis",
        " Department Analysis",
        " Monthly Trends",
        " Issue Duration Analysis",
        " Insights & Recommendations"
    ]
)

st.sidebar.markdown("---")

selected_dept = st.sidebar.selectbox(
    "Filter by Department",
    ["All"] + sorted(df["Department"].unique())
)

if selected_dept != "All":
    df = df[df["Department"] == selected_dept]
st.markdown(
    "<h1 style='text-align:center;'>📚 Library Book Issue Analysis</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center; color:gray;'>Interactive dashboard for analyzing library usage patterns</p>",
    unsafe_allow_html=True
)
st.markdown("---")
if section == " Overview":
    col1, col2, col3 = st.columns(3)

    col1.metric(" Total Issues", len(df))
    col2.metric(" Most Issued Book", df["Book_Title"].value_counts().idxmax())
    col3.metric(" Top Department", df["Department"].value_counts().idxmax())

    st.markdown("---")
    st.subheader(" Quick Summary")

    with st.expander("📄 View Dataset Preview"):
        st.dataframe(df.head(10), use_container_width=True, height=280)
elif section == " Book Analysis":
    st.subheader(" Top 10 Most Issued Books")

    top_books = df["Book_Title"].value_counts().head(10).reset_index()
    top_books.columns = ["Book Title", "Issues"]

    fig = px.bar(
        top_books,
        x="Issues",
        y="Book Title",
        orientation="h",
        color="Issues",
        title="Top 10 Books by Borrowing Frequency"
    )
    st.plotly_chart(fig, use_container_width=True)
elif section == "🏫 Department Analysis":
    st.subheader("🏫 Department-wise Borrowing Analysis")

    dept_data = df["Department"].value_counts().reset_index()
    dept_data.columns = ["Department", "Issues"]

    fig = px.bar(
        dept_data,
        x="Department",
        y="Issues",
        color="Issues",
        title="Borrowing Count by Department"
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# MONTHLY TRENDS
# -------------------------------------------------
elif section == "📅 Monthly Trends":
    st.subheader("📅 Monthly Borrowing Trend")

    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    monthly = (
        df["Issue_Month"]
        .value_counts()
        .reindex(month_order)
        .dropna()
        .reset_index()
    )
    monthly.columns = ["Month", "Issues"]

    fig = px.line(
        monthly,
        x="Month",
        y="Issues",
        markers=True,
        title="Monthly Book Borrowing Pattern"
    )

    st.plotly_chart(fig, use_container_width=True)
elif section == " Issue Duration Analysis":
    st.subheader(" Book Issue Duration Analysis")

    col1, col2 = st.columns(2)

    col1.metric(
        " Average Issue Duration (Days)",
        round(df["Issue_Duration"].mean(), 1)
    )

    col2.metric(
        "Maximum Issue Duration (Days)",
        df["Issue_Duration"].max()
    )

    fig = px.box(
        df,
        x="Department",
        y="Issue_Duration",
        title="Issue Duration by Department"
    )

    st.plotly_chart(fig, use_container_width=True)
elif section == " Insights & Recommendations":
    st.subheader(" Key Insights")

    st.success("• A small set of core academic books accounts for the majority of borrowings.")
    st.success("• Technical departments such as CSE and ECE show higher borrowing frequency.")
    st.success("• Borrowing activity increases during active academic months.")

    st.subheader(" Advanced Insights")
    st.info(
        "• Departments with higher borrowing frequency also tend to retain books for longer durations, "
        "indicating strong academic dependency on core textbooks."
    )
    st.info(
        "• Core engineering subjects have longer issue durations compared to general programming books."
    )

    st.subheader(" Recommendations")
    st.write("• Increase copies of high-demand textbooks.")
    st.write("• Optimize library staffing during peak months.")
    st.write("• Prioritize technical books during procurement planning.")
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Library Analytics Dashboard | Bootcamp Project</p>",
    unsafe_allow_html=True
)
