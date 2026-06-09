import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import base64

def get_base64_img(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

bin_str = get_base64_img("background_slidebar.png")

sidebar_css = f"""
<style>
[data-testid="stSidebar"] {{
    background-image: url("data:background_slidebar.png;base64,{bin_str}");
    background-position: center;
    background-size: cover;
    
    opacity:{0.65};}}
</style>
"""
st.markdown(sidebar_css, unsafe_allow_html=True)

st.set_page_config(layout="wide")
st.title("""Welcome to ZuMaya's (Zubaidah and Humairah) Dashboard!""")
st.image('Banner Mini Project.png')

st.header("""Relation Between Gaming and Academic Performance""")

df = pd.read_csv("clean_data.csv")
#df = pd.read_csv(upload_file)

page = st.sidebar.selectbox("Intro", ["Objectives", "Raw Data"])
if page == "Objectives":
    with st.expander("Objectives"):
        st.write("1. To measure how gaming hours give impacts with students sleep duration and grades.")
        st.write("2. To determine the relationship between study hours and academic performance.")
        st.write("3. To investigate whether student academic performance varies significantly by gender.")
        st.write("4. To identify the differences in gaming and study habits across age and gender.")

elif page == "Raw Data":
    with st.expander("Raw Data"):
        st.write(df)

page = st.sidebar.selectbox("Graph", ["Graph 1", "Graph 2", "Graph 3", "Graph 4"])
if page == "Graph 1":
    st.subheader("Impacts of Gaming Hours with Students Sleep Hours and Grades.")
    df["Gaming Group"] = df["Gaming Hours"]
    df_grouped = (df.groupby("Gaming Group")[["Sleep Hours", "Grades"]].mean().reset_index())
    fig = px.bar(
        df_grouped,
        x="Gaming Group",
        y="Sleep Hours",
        title="Impacts of Gaming Hours with Students Sleep Hours and Grades",
        labels={
            "Gaming Group": "Daily Gaming Hours",
            "Sleep Hours": "Avg Sleep Hours",},)

    fig.add_scatter(
        x=df_grouped["Gaming Group"],
        y=df_grouped["Grades"],
        name="Avg Grades",
        mode="lines+markers",
        yaxis="y2",)  # Map line to the secondary right-hand Y-axis

    fig.update_layout(
        yaxis2=dict(
            title="Academic Performance (Grades)",
            overlaying="y",
            side="right",),
        hovermode="x unified",
        plot_bgcolor="white")

    fig.data[0].marker.color = "#F4A261"
    fig.data[1].line.color = "#1D3557"
    fig.data[1].marker.color = "#1D3557"
    st.plotly_chart(fig)
    st.write("Feedback for graph 1")
    st.feedback("stars")

elif page == "Graph 2":
    st.subheader("Relationship Between Study Hours and Academic Performance")
    sns.set_theme(style="whitegrid")

    df['Study Hours Group'] = df['Study Hours'].round().astype(int)

    summary = df.groupby('Study Hours Group', observed=False)['Grades'].mean().reset_index()

    fig, ax = plt.subplots(figsize=(10, 6))

    line, = ax.plot(
        summary['Study Hours Group'], 
        summary['Grades'], 
        marker='o',              
        color="#E67E22",          
        linewidth=2.5,            
        markersize=8,            
        label='Average Grade (%)')

    for xval, yval in zip(summary['Study Hours Group'], summary['Grades']):
        ax.text(
            xval, 
            yval + 1.5, 
            f"{yval:.2f}%",     
            ha='center',         
            va='bottom',         
            fontweight='bold',  
            color='black',  
            fontsize=11)

    ax.set_xlabel('Daily Study Hours (Hours)', fontsize=12, fontweight='bold', labelpad=10)
    ax.set_ylabel('Average Grades (%)', fontsize=12, fontweight='bold')
    ax.set_title('Relationship Between Study Hours and Academic Performance', fontsize=14, fontweight='bold', pad=15)

    ax.set_ylim(0, 110)
    ax.set_xticks(range(1, 11))

    ax.legend(loc='upper left', fontsize=11, frameon=True, shadow=True)
    ax.grid(True, linestyle='--', alpha=0.4)

    plt.tight_layout()
    st.pyplot(fig)
    st.write("Feedback for graph 2")
    st.feedback("stars")

elif page == "Graph 3":
    st.subheader("Distribution of Student Grades by Gender")

    bins = [0, 20, 40, 60, 80, 100]
    labels = ["0-20", "21-40", "41-60", "61-80", "81-100"]

    df["Grade Range"] = pd.cut(
        df["Grades"], bins=bins, labels=labels, include_lowest=True)

    fig = px.histogram(
        df,
        x="Grade Range",  
        color="Gender",
        barmode="group", 
        title="Distribution of Student Grades by Gender",
        labels={"Grade Range": "Student Grade Range", "Number of Students": "Number of Students"},
        category_orders={
            "Grade Range": labels},
        opacity=0.85,
        color_discrete_sequence=["#4A90E2", "#F4ACB7"],)

    fig.update_layout(
        plot_bgcolor="white",
        yaxis=dict(showgrid=True, gridcolor="#F0F0F0"),
        xaxis=dict(showgrid=False),)

    fig.show()
    st.plotly_chart(fig)
    st.write("Feedback for graph 3")
    st.feedback("stars")

elif page == "Graph 4":
    st.subheader("Differences in Gaming and Study Habits Across Age and Gender.")
    
    df["age"] = df["Age"].astype(str)

    fig = px.box(
        df,
        x="Age",
        y="Gaming Hours",
        color="Gender",
        title="Distribution of Gaming Hours by Age Group and Gender",
        labels={
            "Age": "Age Group",
            "Gaming Hours": "Gaming Hours (Daily)",
            "Gender": "Gender",},
        category_orders={
            "Age": sorted(df["Age"].unique(), key=int)},
        color_discrete_sequence=["#4A90E2", "#F4ACB7", "#E67E22"],)

    fig.update_layout(
        boxmode="group",  # Essential: places the Gender boxes side-by-side for each Age
        plot_bgcolor="white",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="#F0F0F0"),)

    st.plotly_chart(fig)

    fig = px.box(
        df,
        x="Age",
        y="Study Hours",
        color="Gender",
        title="Distribution of Study Hours by Age Group and Gender",
        labels={
            "Age": "Age Group",
            "Study Hours": "Study Hours (Daily)",
            "Gender": "Gender",},
        category_orders={
            "Age": sorted(df["Age"].unique(), key=int)},
        color_discrete_sequence=["#4A90E2", "#F4ACB7", "#E67E22"],)

    fig.update_layout(
        boxmode="group",  # Essential: places the Gender boxes side-by-side for each Age
        plot_bgcolor="white",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="#F0F0F0"),)

    st.plotly_chart(fig)
    st.write("Feedback for graph 4")
    st.feedback("stars")