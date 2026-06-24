
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main App */
.stApp {
    background: linear-gradient(to right, #0f0f0f, #1c1c1c);
    color: white;
    font-family: 'Segoe UI';
}

/* Hero Section */
.hero {
    background: linear-gradient(
    rgba(0,0,0,0.7),
    rgba(0,0,0,0.9)
    ),
    url('https://wallpaperaccess.com/full/2703652.png');

    padding: 80px;
    border-radius: 25px;
    background-size: cover;
    text-align: center;
    margin-bottom: 30px;
}

/* Hero Title */
.hero-title {
    color: #E50914;
    font-size: 65px;
    font-weight: bold;
}

/* Hero Subtitle */
.hero-subtitle {
    color: white;
    font-size: 22px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111111;
    border-right: 2px solid #E50914;
}

/* KPI Cards */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(229,9,20,0.2);
    transition: 0.3s;
}

div[data-testid="metric-container"]:hover {
    transform: scale(1.05);
    border: 1px solid #E50914;
}

/* Buttons */
.stDownloadButton>button {
    background-color: #E50914;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

df = pd.read_csv("netflix_titles.csv")

# ---------------- CLEAN DATA ----------------

df['date_added'] = pd.to_datetime(
    df['date_added'],
    errors='coerce'
)

df['year_added'] = df['date_added'].dt.year

# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">

<div class="hero-title">
🎬 NETFLIX DASHBOARD
</div>

<div class="hero-subtitle">
Interactive Netflix Analytics & Insights
</div>

</div>
""", unsafe_allow_html=True)
st.markdown("""
<h3 style='text-align:center; color:white;'>
🍿 Unlimited Movies, TV Shows & Analytics
</h3>
""", unsafe_allow_html=True)

# ---------------- LOADING ----------------

with st.spinner("Loading Netflix Analytics Dashboard..."):
    pass

# ---------------- SIDEBAR ----------------

st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg",
    width=180
)

st.sidebar.title("🎯 Filters")

selected_type = st.sidebar.multiselect(
    "Select Type",
    options=df['type'].unique(),
    default=df['type'].unique()
)

selected_rating = st.sidebar.multiselect(
    "Select Rating",
    options=df['rating'].dropna().unique(),
    default=df['rating'].dropna().unique()
)

selected_year = st.sidebar.slider(
    "Release Year",
    int(df['release_year'].min()),
    int(df['release_year'].max()),
    (
        int(df['release_year'].min()),
        int(df['release_year'].max())
    )
)

# ---------------- FILTER DATA ----------------

filtered_df = df[
    (df['type'].isin(selected_type)) &
    (df['rating'].isin(selected_rating)) &
    (df['release_year'].between(
        selected_year[0],
        selected_year[1]
    ))
]
search_title = st.sidebar.text_input(
    "🔍 Search Title"
)

if search_title:
    filtered_df = filtered_df[
        filtered_df['title']
        .str.contains(search_title, case=False, na=False)
    ]

# ---------------- KPI CARDS ----------------

# ---------------- PREMIUM KPI CARDS ----------------

st.markdown("""
<h1 style='text-align:center;
color:#ffffff;
font-size:42px;
margin-bottom:30px;'>
📊 Dashboard Overview
</h1>
""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div style="
    background: linear-gradient(135deg,#E50914,#ff4b2b);
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 25px rgba(229,9,20,0.5);
    ">
        <h3 style='color:white;'>🎬 Total Titles</h3>
        <h1 style='color:white;font-size:45px;'>
        {len(filtered_df)}
        </h1>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div style="
    background: linear-gradient(135deg,#7928CA,#FF0080);
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 25px rgba(255,0,128,0.5);
    ">
        <h3 style='color:white;'>🎥 Movies</h3>
        <h1 style='color:white;font-size:45px;'>
        {len(filtered_df[filtered_df['type']=='Movie'])}
        </h1>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div style="
    background: linear-gradient(135deg,#11998e,#38ef7d);
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 25px rgba(56,239,125,0.5);
    ">
        <h3 style='color:white;'>📺 TV Shows</h3>
        <h1 style='color:white;font-size:45px;'>
        {len(filtered_df[filtered_df['type']=='TV Show'])}
        </h1>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div style="
    background: linear-gradient(135deg,#fc4a1a,#f7b733);
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 25px rgba(247,183,51,0.5);
    ">
        <h3 style='color:white;'>🌍 Countries</h3>
        <h1 style='color:white;font-size:45px;'>
        {filtered_df['country'].nunique()}
        </h1>
    </div>
    """, unsafe_allow_html=True)
# ---------------- TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "📈 Charts",
    "🌍 Insights",
    "📋 Dataset"
])

# ---------------- TAB 1 ----------------

with tab1:

    col1, col2 = st.columns(2)

    with col1:

        type_chart = px.pie(
            filtered_df,
            names='type',
            title='Movies vs TV Shows',
            color_discrete_sequence=['#E50914','#ffffff'],
            hole=0.4
        )

        type_chart.update_layout(
            paper_bgcolor='#1c1c1c',
            font_color='white'
        )

        st.plotly_chart(
            type_chart,
            use_container_width=True
        )

    with col2:

        rating_chart = px.histogram(
            filtered_df,
            y='rating',
            color='type',
            title='Ratings Distribution',
            color_discrete_sequence=['#E50914','#ffffff']
        )

        rating_chart.update_layout(
            paper_bgcolor='#1c1c1c',
            font_color='white'
        )

        st.plotly_chart(
            rating_chart,
            use_container_width=True
        )

    top_countries = (
        filtered_df['country']
        .dropna()
        .value_counts()
        .head(10)
    )

    country_chart = px.bar(
        x=top_countries.values,
        y=top_countries.index,
        orientation='h',
        title='Top 10 Countries',
        color=top_countries.values,
        color_continuous_scale='reds'
    )

    country_chart.update_layout(
        paper_bgcolor='#1c1c1c',
        font_color='white'
    )

    st.plotly_chart(
        country_chart,
        use_container_width=True
    )
    release_chart = px.histogram(
    filtered_df,
    x='release_year',
    title='Release Year Distribution',
    color_discrete_sequence=['#E50914']
)

release_chart.update_layout(
    paper_bgcolor='#1c1c1c',
    plot_bgcolor='#1c1c1c',
    font_color='white'
)

st.plotly_chart(
    release_chart,
    use_container_width=True
)
top_ratings = (
    filtered_df['rating']
    .value_counts()
    .head(10)
)

rating_bar = px.bar(
    x=top_ratings.index,
    y=top_ratings.values,
    title='Top Ratings on Netflix',
    color=top_ratings.values,
    color_continuous_scale='reds'
)

rating_bar.update_layout(
    paper_bgcolor='#1c1c1c',
    plot_bgcolor='#1c1c1c',
    font_color='white'
)

st.plotly_chart(
    rating_bar,
    use_container_width=True
)
top_directors = (
    filtered_df['director']
    .dropna()
    .value_counts()
    .head(10)
)

director_chart = px.bar(
    x=top_directors.values,
    y=top_directors.index,
    orientation='h',
    title='Top Directors',
    color=top_directors.values,
    color_continuous_scale='reds'
)

director_chart.update_layout(
    paper_bgcolor='#1c1c1c',
    plot_bgcolor='#1c1c1c',
    font_color='white'
)

st.plotly_chart(
    director_chart,
    use_container_width=True
)
country_data = (
    filtered_df['country']
    .dropna()
    .value_counts()
    .reset_index()
)

country_data.columns = ['country', 'count']

map_chart = px.choropleth(
    country_data,
    locations='country',
    locationmode='country names',
    color='count',
    title='Netflix Content Across Countries',
    color_continuous_scale='Reds'
)

map_chart.update_layout(
    paper_bgcolor='#1c1c1c',
    font_color='white'
)

st.plotly_chart(
    map_chart,
    use_container_width=True
)

# ---------------- TAB 2 ----------------

with tab2:

    year_data = (
        filtered_df['year_added']
        .dropna()
        .value_counts()
        .sort_index()
    )

    line_chart = px.line(
        x=year_data.index,
        y=year_data.values,
        markers=True,
        title='Content Added Over Years'
    )

    line_chart.update_layout(
        paper_bgcolor='#1c1c1c',
        font_color='white'
    )

    st.plotly_chart(
        line_chart,
        use_container_width=True
    )

    genres = (
        filtered_df['listed_in']
        .dropna()
        .str.split(', ', expand=True)
        .stack()
    )

    top_genres = genres.value_counts().head(10)

    genre_chart = px.bar(
        x=top_genres.values,
        y=top_genres.index,
        orientation='h',
        title='Top Genres',
        color=top_genres.values,
        color_continuous_scale='reds'
    )

    genre_chart.update_layout(
        paper_bgcolor='#1c1c1c',
        font_color='white'
    )

    st.plotly_chart(
        genre_chart,
        use_container_width=True
    )
    actors = (
    filtered_df['cast']
    .dropna()
    .str.split(', ', expand=True)
    .stack()
)

top_actors = actors.value_counts().head(10)

actor_chart = px.bar(
    x=top_actors.values,
    y=top_actors.index,
    orientation='h',
    title='Top Actors on Netflix',
    color=top_actors.values,
    color_continuous_scale='reds'
)

actor_chart.update_layout(
    paper_bgcolor='#1c1c1c',
    plot_bgcolor='#1c1c1c',
    font_color='white'
)

st.plotly_chart(
    actor_chart,
    use_container_width=True
)

    # ---------------- INSIGHTS ----------------

st.markdown("## 📌 Key Insights")

st.info(f"""
    ✔ Total Titles: {len(filtered_df)}

    ✔ Most Content Type:
    {filtered_df['type'].mode()[0]}

    ✔ Most Common Rating:
    {filtered_df['rating'].mode()[0]}

    ✔ Top Genre:
    {top_genres.index[0]}
    """)

# ---------------- TAB 3 ----------------

with tab3:

    with st.expander("📋 View Full Dataset"):

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

    csv = filtered_df.to_csv(index=False)

    st.download_button(
        label="⬇ Download Filtered Data",
        data=csv,
        file_name="filtered_netflix_data.csv",
        mime="text/csv"
    )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "<center>🚀| Netflix Analytics Dashboard</center>",
    unsafe_allow_html=True
)

