import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
from streamlit_option_menu import option_menu
import requests
from PIL import Image
import time
from datetime import datetime
import re

# Page configuration
st.set_page_config(
    page_title="Netflix Content Analysis Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Netflix-like styling with more animations
st.markdown("""
<style>
    /* Import Netflix-like fonts */
    @import url('https://fonts.googleapis.com/css2?family=Netflix+Sans:wght@300;400;500;700;900&display=swap');
    
    /* Global Netflix styling */
    * {
        font-family: 'Netflix Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Netflix-inspired main header with enhanced animations */
    .main-header {
        background: linear-gradient(135deg, #e50914, #b81d13, #8b0000);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(229, 9, 20, 0.4);
        position: relative;
        overflow: hidden;
        animation: headerGlow 3s ease-in-out infinite alternate;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        animation: shimmer 3s infinite;
    }
    
    .main-header h1 {
        color: white;
        font-size: 3.5rem;
        font-weight: 900;
        margin: 0;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.7);
        animation: titleBounce 2s ease-in-out infinite;
        letter-spacing: -1px;
    }
    
    .main-header p {
        color: #f5f5f1;
        font-size: 1.3rem;
        margin: 0.5rem 0 0 0;
        font-weight: 300;
        animation: subtitleFade 2s ease-in-out infinite alternate;
    }
    
    /* Enhanced metric cards with Netflix-style animations */
    .metric-card {
        background: linear-gradient(135deg, #141414, #1a1a1a, #2d2d2d);
        padding: 2rem;
        border-radius: 12px;
        border-left: 5px solid #e50914;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        margin: 1rem 0;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .metric-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 12px 35px rgba(229, 9, 20, 0.3);
        border-left-color: #ff6b6b;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, #e50914, #ff6b6b, #e50914);
        animation: progressBar 2s ease-in-out infinite;
    }
    
    .metric-value {
        font-size: 3rem;
        font-weight: 700;
        color: #e50914;
        margin: 0;
        text-shadow: 0 0 10px rgba(229, 9, 20, 0.5);
        animation: numberCount 1.5s ease-out;
    }
    
    .metric-label {
        font-size: 1.1rem;
        color: #b3b3b3;
        margin: 0.5rem 0 0 0;
        font-weight: 400;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Enhanced section headers */
    .section-header {
        background: linear-gradient(90deg, #e50914, #b81d13, #8b0000);
        color: white;
        padding: 1rem 2rem;
        border-radius: 10px;
        margin: 2rem 0 1rem 0;
        font-size: 1.6rem;
        font-weight: 700;
        box-shadow: 0 4px 20px rgba(229, 9, 20, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        animation: slideShine 2s infinite;
    }
    
    /* Enhanced chart containers */
    .chart-container {
        background: linear-gradient(135deg, #141414, #1a1a1a);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 30px rgba(0,0,0,0.5);
        border: 1px solid #333;
        position: relative;
        overflow: hidden;
    }
    
    .chart-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: radial-gradient(circle at 50% 50%, rgba(229, 9, 20, 0.05) 0%, transparent 70%);
        pointer-events: none;
    }
    
    /* Enhanced insight boxes */
    .insight-box {
        background: linear-gradient(135deg, #0f0f0f, #1a1a1a, #2d2d2d);
        padding: 2rem;
        border-radius: 12px;
        border-left: 5px solid #e50914;
        margin: 1rem 0;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        position: relative;
        transition: all 0.3s ease;
    }
    
    .insight-box:hover {
        transform: translateX(5px);
        box-shadow: 0 12px 35px rgba(229, 9, 20, 0.2);
    }
    
    .insight-text {
        color: #e5e5e5;
        font-size: 1.1rem;
        line-height: 1.7;
        margin: 0;
        font-weight: 400;
    }
    
    /* Netflix-style sidebar */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #141414, #1a1a1a, #2d2d2d);
        border-right: 1px solid #333;
    }
    
    /* Enhanced selectbox styling */
    .stSelectbox > div > div {
        background-color: #2d2d2d;
        color: white;
        border: 1px solid #444;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #e50914;
        box-shadow: 0 0 10px rgba(229, 9, 20, 0.3);
    }
    
    /* Netflix-style buttons */
    .stButton > button {
        background: linear-gradient(135deg, #e50914, #b81d13);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(229, 9, 20, 0.4);
        background: linear-gradient(135deg, #ff6b6b, #e50914);
    }
    
    /* Enhanced animation classes */
    .fade-in {
        animation: fadeInUp 1.2s ease-out;
    }
    
    @keyframes fadeInUp {
        from { 
            opacity: 0; 
            transform: translateY(30px); 
        }
        to { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    .slide-in-left {
        animation: slideInLeft 1s ease-out;
    }
    
    @keyframes slideInLeft {
        from { 
            opacity: 0; 
            transform: translateX(-60px); 
        }
        to { 
            opacity: 1; 
            transform: translateX(0); 
        }
    }
    
    .slide-in-right {
        animation: slideInRight 1s ease-out;
    }
    
    @keyframes slideInRight {
        from { 
            opacity: 0; 
            transform: translateX(60px); 
        }
        to { 
            opacity: 1; 
            transform: translateX(0); 
        }
    }
    
    .pulse {
        animation: pulse 2.5s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { 
            transform: scale(1); 
            box-shadow: 0 0 0 0 rgba(229, 9, 20, 0.4);
        }
        50% { 
            transform: scale(1.05); 
            box-shadow: 0 0 0 10px rgba(229, 9, 20, 0);
        }
    }
    
    /* New Netflix-style animations */
    @keyframes headerGlow {
        from { box-shadow: 0 8px 32px rgba(229, 9, 20, 0.4); }
        to { box-shadow: 0 8px 32px rgba(229, 9, 20, 0.6), 0 0 20px rgba(229, 9, 20, 0.3); }
    }
    
    @keyframes shimmer {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    @keyframes titleBounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    
    @keyframes subtitleFade {
        from { opacity: 0.8; }
        to { opacity: 1; }
    }
    
    @keyframes progressBar {
        0% { transform: scaleX(0); }
        100% { transform: scaleX(1); }
    }
    
    @keyframes numberCount {
        from { 
            opacity: 0; 
            transform: scale(0.5); 
        }
        to { 
            opacity: 1; 
            transform: scale(1); 
        }
    }
    
    @keyframes slideShine {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    /* Netflix-style loading animation */
    .netflix-loading {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid rgba(229, 9, 20, 0.3);
        border-radius: 50%;
        border-top-color: #e50914;
        animation: spin 1s ease-in-out infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Netflix-style hover effects for charts */
    .plotly-graph-div:hover {
        transform: scale(1.02);
        transition: transform 0.3s ease;
    }
    
    /* Netflix-style scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #141414;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #e50914;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #ff6b6b;
    }
    
    /* Netflix-style focus effects */
    .stSelectbox > div > div:focus {
        border-color: #e50914;
        box-shadow: 0 0 0 2px rgba(229, 9, 20, 0.3);
    }
    
    /* Netflix-style data table */
    .stDataFrame {
        background: #141414;
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Netflix-style success/error messages */
    .stSuccess {
        background: linear-gradient(135deg, #00d4aa, #00a085);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .stError {
        background: linear-gradient(135deg, #e50914, #b81d13);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* Advanced Netflix-style animations */
    .floating {
        animation: floating 3s ease-in-out infinite;
    }
    
    @keyframes floating {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .wiggle {
        animation: wiggle 1s ease-in-out infinite;
    }
    
    @keyframes wiggle {
        0%, 100% { transform: rotate(0deg); }
        25% { transform: rotate(1deg); }
        75% { transform: rotate(-1deg); }
    }
    
    .glow {
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { box-shadow: 0 0 5px #e50914, 0 0 10px #e50914, 0 0 15px #e50914; }
        to { box-shadow: 0 0 10px #e50914, 0 0 20px #e50914, 0 0 30px #e50914; }
    }
    
    .slide-up {
        animation: slideUp 0.8s ease-out;
    }
    
    @keyframes slideUp {
        from { 
            opacity: 0; 
            transform: translateY(50px); 
        }
        to { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    .zoom-in {
        animation: zoomIn 0.6s ease-out;
    }
    
    @keyframes zoomIn {
        from { 
            opacity: 0; 
            transform: scale(0.3); 
        }
        to { 
            opacity: 1; 
            transform: scale(1); 
        }
    }
    
    .rotate-in {
        animation: rotateIn 1s ease-out;
    }
    
    @keyframes rotateIn {
        from { 
            opacity: 0; 
            transform: rotate(-180deg) scale(0.5); 
        }
        to { 
            opacity: 1; 
            transform: rotate(0deg) scale(1); 
        }
    }
    
    .bounce-in {
        animation: bounceIn 1.2s ease-out;
    }
    
    @keyframes bounceIn {
        0% { 
            opacity: 0; 
            transform: scale(0.3); 
        }
        50% { 
            opacity: 1; 
            transform: scale(1.05); 
        }
        70% { 
            transform: scale(0.9); 
        }
        100% { 
            opacity: 1; 
            transform: scale(1); 
        }
    }
    
    .slide-in-bottom {
        animation: slideInBottom 1s ease-out;
    }
    
    @keyframes slideInBottom {
        from { 
            opacity: 0; 
            transform: translateY(100px); 
        }
        to { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    .fade-in-scale {
        animation: fadeInScale 1.5s ease-out;
    }
    
    @keyframes fadeInScale {
        from { 
            opacity: 0; 
            transform: scale(0.8); 
        }
        to { 
            opacity: 1; 
            transform: scale(1); 
        }
    }
    
    /* Netflix-style card hover effects */
    .netflix-card {
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        cursor: pointer;
    }
    
    .netflix-card:hover {
        transform: translateY(-8px) scale(1.03);
        box-shadow: 0 20px 40px rgba(229, 9, 20, 0.3);
    }
    
    /* Netflix-style text animations */
    .text-shimmer {
        background: linear-gradient(90deg, #e50914, #ff6b6b, #e50914);
        background-size: 200% 100%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: textShimmer 3s ease-in-out infinite;
    }
    
    @keyframes textShimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    
    /* Netflix-style progress indicators */
    .progress-ring {
        width: 60px;
        height: 60px;
        transform: rotate(-90deg);
    }
    
    .progress-ring-circle {
        stroke: #e50914;
        stroke-width: 4;
        fill: transparent;
        stroke-dasharray: 157;
        stroke-dashoffset: 157;
        animation: progressRing 2s ease-in-out forwards;
    }
    
    @keyframes progressRing {
        to { stroke-dashoffset: 0; }
    }
    
    /* Netflix-style particle effects */
    .particles {
        position: relative;
        overflow: hidden;
    }
    
    .particles::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: 
            radial-gradient(2px 2px at 20px 30px, #e50914, transparent),
            radial-gradient(2px 2px at 40px 70px, rgba(229, 9, 20, 0.5), transparent),
            radial-gradient(1px 1px at 90px 40px, #ff6b6b, transparent),
            radial-gradient(1px 1px at 130px 80px, rgba(229, 9, 20, 0.3), transparent);
        background-repeat: repeat;
        background-size: 200px 200px;
        animation: particles 20s linear infinite;
        opacity: 0.3;
    }
    
    @keyframes particles {
        0% { transform: translateY(0); }
        100% { transform: translateY(-200px); }
    }
    
    /* Netflix-style morphing shapes */
    .morphing-shape {
        width: 100px;
        height: 100px;
        background: linear-gradient(45deg, #e50914, #ff6b6b);
        border-radius: 50%;
        animation: morphing 4s ease-in-out infinite;
    }
    
    @keyframes morphing {
        0%, 100% { 
            border-radius: 50%; 
            transform: rotate(0deg); 
        }
        25% { 
            border-radius: 20%; 
            transform: rotate(90deg); 
        }
        50% { 
            border-radius: 0%; 
            transform: rotate(180deg); 
        }
        75% { 
            border-radius: 20%; 
            transform: rotate(270deg); 
        }
    }
    
    /* Netflix-style wave animation */
    .wave {
        position: relative;
        overflow: hidden;
    }
    
    .wave::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        animation: wave 3s infinite;
    }
    
    @keyframes wave {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    /* Netflix-style typing animation */
    .typing {
        overflow: hidden;
        border-right: 2px solid #e50914;
        white-space: nowrap;
        animation: typing 3s steps(40, end), blink 1s infinite;
    }
    
    @keyframes typing {
        from { width: 0; }
        to { width: 100%; }
    }
    
    @keyframes blink {
        0%, 50% { border-color: #e50914; }
        51%, 100% { border-color: transparent; }
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    """Load and preprocess the Netflix dataset"""
    try:
        df = pd.read_csv('Netflix Dataset.csv')
        
        # Data preprocessing
        df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')
        df['Year'] = df['Release_Date'].dt.year
        df['Month'] = df['Release_Date'].dt.month
        
        # Clean duration column
        df['Duration_Minutes'] = df['Duration'].str.extract(r'(\d+)').astype(float)
        df['Duration_Seasons'] = df['Duration'].str.extract(r'(\d+)\s*Season').astype(float)
        
        # Clean country data
        df['Country'] = df['Country'].fillna('Unknown')
        df['Country'] = df['Country'].str.split(',').str[0].str.strip()
        
        # Clean director and cast data
        df['Director'] = df['Director'].fillna('Unknown')
        df['Cast'] = df['Cast'].fillna('Unknown')
        
        # Extract genres from Type column
        df['Genres'] = df['Type'].fillna('Unknown')
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def create_animated_metric(value, label, icon="📊", animation_class="bounce-in"):
    """Create an animated metric card with enhanced animations"""
    return f"""
    <div class="metric-card {animation_class} netflix-card particles">
        <div class="metric-value text-shimmer">{icon} {value:,}</div>
        <div class="metric-label">{label}</div>
    </div>
    """

def create_section_header(title):
    """Create a styled section header with enhanced animations"""
    return f"""
    <div class="section-header slide-in-left wave glow">
        {title}
    </div>
    """

def main():
    # Load data
    df = load_data()
    if df is None:
        st.error("Failed to load data. Please check if 'Netflix Dataset.csv' exists.")
        return
    
    # Enhanced Netflix-style main header
    st.markdown("""
    <div class="main-header fade-in">
        <h1>🎬 Netflix Content Analysis Dashboard</h1>
        <p>Strategic Insights for Content Trends & Recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Add interactive features
    st.markdown("### 🎮 Interactive Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🎬 Random Content", help="Discover random content from the dataset"):
            random_content = df.sample(1).iloc[0]
            st.success(f"🎬 **{random_content['Title']}** ({random_content['Category']}) - {random_content['Rating']}")
    
    with col2:
        if st.button("📊 Quick Stats", help="Show quick dataset statistics"):
            st.info(f"📊 **{len(df):,}** total titles • **{df['Country'].nunique()}** countries • **{df['Rating'].nunique()}** ratings")
    
    with col3:
        if st.button("🎯 Top Pick", help="Show top-rated content"):
            top_content = df.sort_values('Rating', ascending=False).iloc[0]
            st.success(f"⭐ **{top_content['Title']}** - Rated {top_content['Rating']}")
    
    st.markdown("---")
    
    # Sidebar navigation with enhanced features
    with st.sidebar:
        st.markdown("### 🎯 Navigation")
        selected = option_menu(
            menu_title=None,
            options=["📊 Overview", "🎭 Content Analysis", "🌍 Global Trends", "📈 Time Analysis", "🔍 Deep Dive", "🎬 Content Explorer", "🎯 Recommendations", "📊 Custom Reports", "⚖️ Content Compare", "🎪 Advanced Analytics", "🎮 Interactive Games", "🤖 AI Insights", "📱 Real-time Analytics", "🎨 Content Creator"],
            icons=["bar-chart", "film", "globe", "calendar", "search", "play", "star", "file-text", "balance-scale", "chart-line", "gamepad", "robot", "smartphone", "palette"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#221f1f"},
                "icon": {"color": "#e50914", "font-size": "20px"},
                "nav-link": {
                    "font-size": "16px",
                    "text-align": "left",
                    "margin": "0px",
                    "--hover-color": "#2d2d2d",
                    "color": "#f5f5f1"
                },
                "nav-link-selected": {"background-color": "#e50914"},
            }
        )
        
        # Enhanced sidebar features
        st.markdown("---")
        st.markdown("### 🔍 Quick Search")
        search_term = st.text_input("Search content...", placeholder="Type title, director, or cast...", key="sidebar_search")
        
        st.markdown("### 🎨 Theme Settings")
        theme_mode = st.selectbox("Theme", ["Dark", "Darker", "Netflix Classic"], key="theme_selector")
        
        st.markdown("### 🎯 Quick Stats")
        st.metric("Total Titles", f"{len(df):,}")
        st.metric("Countries", f"{df['Country'].nunique()}")
        st.metric("Avg Rating", f"{df['Rating'].mode().iloc[0] if not df['Rating'].mode().empty else 'N/A'}")
        
        st.markdown("### 🎮 Quick Actions")
        if st.button("🎲 Random Content", key="random_btn"):
            random_content = df.sample(1).iloc[0]
            st.success(f"🎬 **{random_content['Title']}**")
        
        if st.button("⭐ Top Rated", key="top_rated_btn"):
            top_content = df.sort_values('Rating', ascending=False).iloc[0]
            st.success(f"⭐ **{top_content['Title']}** - {top_content['Rating']}")
        
        if st.button("🌍 Most Countries", key="countries_btn"):
            country_counts = df['Country'].value_counts()
            st.success(f"🌍 **{country_counts.index[0]}** - {country_counts.iloc[0]} titles")
    
    # Overview Section
    if selected == "📊 Overview":
        st.markdown(create_section_header("📊 Dataset Overview"), unsafe_allow_html=True)
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(create_animated_metric(len(df), "Total Content", "🎬", "bounce-in"), unsafe_allow_html=True)
        
        with col2:
            movies_count = len(df[df['Category'] == 'Movie'])
            st.markdown(create_animated_metric(movies_count, "Movies", "🎥", "zoom-in"), unsafe_allow_html=True)
        
        with col3:
            tv_count = len(df[df['Category'] == 'TV Show'])
            st.markdown(create_animated_metric(tv_count, "TV Shows", "📺", "slide-up"), unsafe_allow_html=True)
        
        with col4:
            countries_count = df['Country'].nunique()
            st.markdown(create_animated_metric(countries_count, "Countries", "🌍", "rotate-in"), unsafe_allow_html=True)
        
        # Content distribution pie chart
        st.markdown(create_section_header("🎭 Content Distribution"), unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = px.pie(
                df, 
                names='Category', 
                title="Movies vs TV Shows Distribution",
                color_discrete_sequence=['#e50914', '#b81d13']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box slide-in-right floating netflix-card">
                <h4 style="color: #e50914; margin-top: 0;" class="text-shimmer">Key Insight</h4>
                <p class="insight-text">
                    Netflix's catalog shows a <strong>{:.1f}%</strong> to <strong>{:.1f}%</strong> split between Movies and TV Shows, 
                    indicating a balanced content strategy that caters to different viewing preferences.
                </p>
                <div class="morphing-shape" style="width: 30px; height: 30px; margin-top: 1rem;"></div>
            </div>
            """.format(
                movies_count/len(df)*100, 
                tv_count/len(df)*100
            ), unsafe_allow_html=True)
        
        # Top countries
        st.markdown(create_section_header("🌍 Top Contributing Countries"), unsafe_allow_html=True)
        
        country_counts = df['Country'].value_counts().head(10)
        
        fig = px.bar(
            x=country_counts.values,
            y=country_counts.index,
            orientation='h',
            title="Top 10 Countries by Content Count",
            color=country_counts.values,
            color_continuous_scale='Reds'
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='white',
            yaxis={'categoryorder': 'total ascending'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Content Analysis Section
    elif selected == "🎭 Content Analysis":
        st.markdown(create_section_header("🎭 Content Analysis"), unsafe_allow_html=True)
        
        # Rating distribution
        st.markdown(create_section_header("📊 Rating Distribution"), unsafe_allow_html=True)
        
        rating_counts = df['Rating'].value_counts()
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = px.bar(
                x=rating_counts.index,
                y=rating_counts.values,
                title="Content Rating Distribution",
                color=rating_counts.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                xaxis_title="Rating",
                yaxis_title="Count"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box fade-in">
                <h4 style="color: #e50914; margin-top: 0;">Rating Insights</h4>
                <p class="insight-text">
                    <strong>TV-MA</strong> content dominates with <strong>{:.1f}%</strong> of the catalog, 
                    followed by <strong>TV-14</strong> at <strong>{:.1f}%</strong>. 
                    This suggests Netflix targets mature audiences.
                </p>
            </div>
            """.format(
                rating_counts.get('TV-MA', 0)/len(df)*100,
                rating_counts.get('TV-14', 0)/len(df)*100
            ), unsafe_allow_html=True)
        
        # Duration analysis
        st.markdown(create_section_header("⏱️ Duration Analysis"), unsafe_allow_html=True)
        
        # Movies duration
        movies_df = df[df['Category'] == 'Movie'].copy()
        movies_df = movies_df.dropna(subset=['Duration_Minutes'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(
                movies_df,
                x='Duration_Minutes',
                nbins=30,
                title="Movie Duration Distribution",
                color_discrete_sequence=['#e50914']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                xaxis_title="Duration (Minutes)",
                yaxis_title="Count"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # TV Shows seasons
            tv_df = df[df['Category'] == 'TV Show'].copy()
            tv_df = tv_df.dropna(subset=['Duration_Seasons'])
            
            fig = px.histogram(
                tv_df,
                x='Duration_Seasons',
                nbins=20,
                title="TV Show Seasons Distribution",
                color_discrete_sequence=['#b81d13']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                xaxis_title="Number of Seasons",
                yaxis_title="Count"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Global Trends Section
    elif selected == "🌍 Global Trends":
        st.markdown(create_section_header("🌍 Global Content Trends"), unsafe_allow_html=True)
        
        # Country analysis
        country_analysis = df.groupby('Country').agg({
            'Show_Id': 'count',
            'Category': lambda x: (x == 'Movie').sum(),
            'Year': 'mean'
        }).round(1)
        country_analysis.columns = ['Total_Content', 'Movies', 'Year']
        country_analysis['TV_Shows'] = country_analysis['Total_Content'] - country_analysis['Movies']
        country_analysis = country_analysis.sort_values('Total_Content', ascending=False).head(15)
        
        # Create subplot
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Total Content by Country', 'Movies vs TV Shows by Country', 
                          'Average Release Year by Country', 'Content Distribution'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"type": "pie"}]]
        )
        
        # Total content bar chart
        fig.add_trace(
            go.Bar(x=country_analysis.index, y=country_analysis['Total_Content'], 
                   name='Total Content', marker_color='#e50914'),
            row=1, col=1
        )
        
        # Movies vs TV Shows
        fig.add_trace(
            go.Bar(x=country_analysis.index, y=country_analysis['Movies'], 
                   name='Movies', marker_color='#e50914'),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(x=country_analysis.index, y=country_analysis['TV_Shows'], 
                   name='TV Shows', marker_color='#b81d13'),
            row=1, col=2
        )
        
        # Average release year
        fig.add_trace(
            go.Scatter(x=country_analysis.index, y=country_analysis['Year'], 
                      mode='markers+lines', name='Avg Release Year', 
                      marker_color='#f5f5f1', line_color='#e50914'),
            row=2, col=1
        )
        
        # Pie chart for top countries
        top_countries = country_analysis.head(8)
        fig.add_trace(
            go.Pie(labels=top_countries.index, values=top_countries['Total_Content'], 
                   name="Top Countries"),
            row=2, col=2
        )
        
        fig.update_layout(
            height=800,
            showlegend=True,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='white'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Insights
        st.markdown("""
        <div class="insight-box fade-in">
            <h4 style="color: #e50914; margin-top: 0;">Global Content Insights</h4>
            <p class="insight-text">
                <strong>United States</strong> dominates with <strong>{}</strong> titles, representing <strong>{:.1f}%</strong> of total content. 
                <strong>India</strong> follows with <strong>{}</strong> titles, showing strong international presence. 
                The data reveals Netflix's global expansion strategy with content from over <strong>{}</strong> countries.
            </p>
        </div>
        """.format(
            country_analysis.iloc[0]['Total_Content'],
            country_analysis.iloc[0]['Total_Content']/len(df)*100,
            country_analysis.iloc[1]['Total_Content'],
            df['Country'].nunique()
        ), unsafe_allow_html=True)
    
    # Time Analysis Section
    elif selected == "📈 Time Analysis":
        st.markdown(create_section_header("📈 Content Trends Over Time"), unsafe_allow_html=True)
        
        # Yearly trends
        yearly_trends = df.groupby(['Year', 'Category']).size().reset_index(name='Count')
        yearly_trends = yearly_trends.dropna(subset=['Year'])
        
        fig = px.line(
            yearly_trends,
            x='Year',
            y='Count',
            color='Category',
            title="Content Release Trends Over Time",
            color_discrete_sequence=['#e50914', '#b81d13']
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='white',
            xaxis_title="Year",
            yaxis_title="Number of Releases"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Monthly trends
        monthly_trends = df.groupby(['Month', 'Category']).size().reset_index(name='Count')
        monthly_trends = monthly_trends.dropna(subset=['Month'])
        
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        monthly_trends['Month_Name'] = monthly_trends['Month'].map(lambda x: month_names[int(x)-1] if pd.notna(x) else 'Unknown')
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                monthly_trends,
                x='Month_Name',
                y='Count',
                color='Category',
                title="Content Release by Month",
                color_discrete_sequence=['#e50914', '#b81d13']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                xaxis_title="Month",
                yaxis_title="Number of Releases"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Peak years analysis
            peak_years = df.groupby('Year').size().sort_values(ascending=False).head(5)
            
            fig = px.bar(
                x=peak_years.index,
                y=peak_years.values,
                title="Top 5 Peak Release Years",
                color=peak_years.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                xaxis_title="Year",
                yaxis_title="Number of Releases"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Time-based insights
        st.markdown("""
        <div class="insight-box fade-in">
            <h4 style="color: #e50914; margin-top: 0;">Temporal Insights</h4>
            <p class="insight-text">
                Content releases peaked in <strong>{}</strong> with <strong>{}</strong> titles, 
                indicating Netflix's aggressive expansion during this period. 
                The trend shows consistent growth in both Movies and TV Shows, 
                with seasonal variations in release patterns.
            </p>
        </div>
        """.format(
            peak_years.index[0],
            peak_years.iloc[0]
        ), unsafe_allow_html=True)
    
    # Deep Dive Section
    elif selected == "🔍 Deep Dive":
        st.markdown(create_section_header("🔍 Deep Dive Analysis"), unsafe_allow_html=True)
        
        # Interactive filters
        st.markdown("### 🎛️ Interactive Filters")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            selected_country = st.selectbox(
                "Select Country",
                ['All'] + sorted(df['Country'].unique().tolist())
            )
        
        with col2:
            selected_category = st.selectbox(
                "Select Category",
                ['All', 'Movie', 'TV Show']
            )
        
        with col3:
            # Filter out NaN values and sort ratings
            ratings = df['Rating'].dropna().unique().tolist()
            selected_rating = st.selectbox(
                "Select Rating",
                ['All'] + sorted(ratings)
            )
        
        # Apply filters
        filtered_df = df.copy()
        
        if selected_country != 'All':
            filtered_df = filtered_df[filtered_df['Country'] == selected_country]
        
        if selected_category != 'All':
            filtered_df = filtered_df[filtered_df['Category'] == selected_category]
        
        if selected_rating != 'All':
            filtered_df = filtered_df[filtered_df['Rating'] == selected_rating]
        
        # Display filtered results
        st.markdown(f"### 📊 Filtered Results ({len(filtered_df)} items)")
        
        if len(filtered_df) > 0:
            # Top genres in filtered data
            genre_counts = filtered_df['Genres'].value_counts().head(10)
            
            fig = px.treemap(
                genre_counts,
                values=genre_counts.values,
                names=genre_counts.index,
                title="Top Genres Distribution",
                color=genre_counts.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Sample data table
            st.markdown("### 📋 Sample Data")
            display_df = filtered_df[['Title', 'Category', 'Country', 'Release_Date', 'Rating', 'Duration']].head(20)
            st.dataframe(display_df, use_container_width=True)
            
            # Download button
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Filtered Data as CSV",
                data=csv,
                file_name=f"netflix_filtered_{selected_country}_{selected_category}_{selected_rating}.csv",
                mime="text/csv"
            )
        else:
            st.warning("No data matches the selected filters. Please adjust your selection.")
        
        # Strategic recommendations
        st.markdown(create_section_header("💡 Strategic Recommendations"), unsafe_allow_html=True)
        
        st.markdown("""
        <div class="insight-box fade-in">
            <h4 style="color: #e50914; margin-top: 0;">Content Strategy Recommendations</h4>
            <p class="insight-text">
                <strong>1. Genre Diversification:</strong> Focus on underrepresented genres to capture niche audiences.<br><br>
                <strong>2. International Expansion:</strong> Increase content from emerging markets to boost global reach.<br><br>
                <strong>3. Original Content:</strong> Invest more in original productions to reduce licensing dependencies.<br><br>
                <strong>4. Seasonal Planning:</strong> Optimize release schedules based on historical performance data.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Content Explorer Section
    elif selected == "🎬 Content Explorer":
        st.markdown(create_section_header("🎬 Content Explorer"), unsafe_allow_html=True)
        
        # Enhanced search functionality
        col1, col2 = st.columns([3, 1])
        
        with col1:
            search_input = st.text_input("🔍 Search Content", placeholder="Type title, director, or cast...", key="main_search")
        
        with col2:
            search_type = st.selectbox("Search Type", ["All", "Title", "Director", "Cast", "Description"], key="search_type")
        
        # Filter options
        col3, col4 = st.columns(2)
        with col3:
            show_movies_only = st.checkbox("🎬 Movies Only", key="movies_filter")
        with col4:
            show_tv_only = st.checkbox("📺 TV Shows Only", key="tv_filter")
        
        # Apply search
        if search_input:
            if search_type == "All":
                search_results = df[
                    df['Title'].str.contains(search_input, case=False, na=False) |
                    df['Director'].str.contains(search_input, case=False, na=False) |
                    df['Cast'].str.contains(search_input, case=False, na=False) |
                    df['Description'].str.contains(search_input, case=False, na=False)
                ]
            elif search_type == "Title":
                search_results = df[df['Title'].str.contains(search_input, case=False, na=False)]
            elif search_type == "Director":
                search_results = df[df['Director'].str.contains(search_input, case=False, na=False)]
            elif search_type == "Cast":
                search_results = df[df['Cast'].str.contains(search_input, case=False, na=False)]
            elif search_type == "Description":
                search_results = df[df['Description'].str.contains(search_input, case=False, na=False)]
            
            st.markdown(f"### 🔍 Search Results for '{search_input}' ({len(search_results)} found)")
        else:
            search_results = df
            st.markdown("### 🎬 All Content")
        
        # Apply filters
        if show_movies_only:
            search_results = search_results[search_results['Category'] == 'Movie']
        if show_tv_only:
            search_results = search_results[search_results['Category'] == 'TV Show']
        
        # Content cards display
        if len(search_results) > 0:
            st.markdown("### 🎭 Content Cards")
            
            # Display content in cards
            for i in range(0, min(len(search_results), 20), 4):
                cols = st.columns(4)
                for j, col in enumerate(cols):
                    if i + j < len(search_results):
                        content = search_results.iloc[i + j]
                        
                        with col:
                            st.markdown(f"""
                            <div class="netflix-card bounce-in" style="margin: 10px 0; padding: 15px; background: linear-gradient(135deg, #1a1a1a, #2d2d2d); border-radius: 10px; border-left: 4px solid #e50914;">
                                <h4 style="color: #e50914; margin: 0 0 10px 0; font-size: 1.1rem;">{content['Title'][:30]}{'...' if len(content['Title']) > 30 else ''}</h4>
                                <p style="color: #b3b3b3; margin: 5px 0; font-size: 0.9rem;"><strong>Type:</strong> {content['Category']}</p>
                                <p style="color: #b3b3b3; margin: 5px 0; font-size: 0.9rem;"><strong>Rating:</strong> {content['Rating']}</p>
                                <p style="color: #b3b3b3; margin: 5px 0; font-size: 0.9rem;"><strong>Country:</strong> {content['Country'][:20]}{'...' if len(str(content['Country'])) > 20 else ''}</p>
                                <p style="color: #b3b3b3; margin: 5px 0; font-size: 0.8rem;"><strong>Duration:</strong> {content['Duration']}</p>
                            </div>
                            """, unsafe_allow_html=True)
            
            # Pagination
            if len(search_results) > 20:
                st.markdown(f"*Showing first 20 results out of {len(search_results)} total*")
        else:
            st.warning("No content found matching your search criteria.")
        
        # Content statistics
        st.markdown("### 📊 Content Statistics")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Movies Found", len(search_results[search_results['Category'] == 'Movie']))
        with col2:
            st.metric("TV Shows Found", len(search_results[search_results['Category'] == 'TV Show']))
        with col3:
            st.metric("Total Results", len(search_results))
    
    # Recommendations Section
    elif selected == "🎯 Recommendations":
        st.markdown(create_section_header("🎯 Content Recommendations"), unsafe_allow_html=True)
        
        # Recommendation engine
        st.markdown("### 🎬 Personalized Recommendations")
        
        # User preferences
        col1, col2 = st.columns(2)
        
        with col1:
            preferred_genre = st.selectbox("Preferred Genre", 
                ['All'] + sorted(df['Genres'].str.split(',').explode().str.strip().unique().tolist()))
            preferred_country = st.selectbox("Preferred Country", 
                ['All'] + sorted(df['Country'].unique().tolist()))
        
        with col2:
            preferred_rating = st.selectbox("Preferred Rating", 
                ['All'] + sorted(df['Rating'].dropna().unique().tolist()))
            content_type = st.selectbox("Content Type", ['All', 'Movie', 'TV Show'])
        
        # Generate recommendations
        recommendations = df.copy()
        
        if preferred_genre != 'All':
            recommendations = recommendations[recommendations['Genres'].str.contains(preferred_genre, case=False, na=False)]
        
        if preferred_country != 'All':
            recommendations = recommendations[recommendations['Country'] == preferred_country]
        
        if preferred_rating != 'All':
            recommendations = recommendations[recommendations['Rating'] == preferred_rating]
        
        if content_type != 'All':
            recommendations = recommendations[recommendations['Category'] == content_type]
        
        # Sort by rating and duration
        recommendations = recommendations.sort_values(['Rating', 'Release_Date'], ascending=[False, False])
        
        st.markdown(f"### 🎭 Recommended Content ({len(recommendations)} found)")
        
        if len(recommendations) > 0:
            # Top 10 recommendations
            top_recommendations = recommendations.head(10)
            
            for i, (_, content) in enumerate(top_recommendations.iterrows(), 1):
                st.markdown(f"""
                <div class="insight-box slide-in-right" style="margin: 15px 0;">
                    <div style="display: flex; align-items: center;">
                        <div style="background: #e50914; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">{i}</div>
                        <div>
                            <h4 style="color: #e50914; margin: 0 0 5px 0;">{content['Title']}</h4>
                            <p style="color: #b3b3b3; margin: 0; font-size: 0.9rem;">
                                <strong>{content['Category']}</strong> • {content['Rating']} • {content['Country']} • {content['Duration']}
                            </p>
                            <p style="color: #e5e5e5; margin: 5px 0 0 0; font-size: 0.85rem;">
                                {content['Description'][:150]}{'...' if len(content['Description']) > 150 else ''}
                            </p>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("No recommendations found with your preferences. Try adjusting your filters.")
        
        # Recommendation insights
        st.markdown("### 💡 Recommendation Insights")
        
        # Genre analysis
        genre_counts = df['Genres'].str.split(',').explode().str.strip().value_counts().head(5)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                x=genre_counts.values,
                y=genre_counts.index,
                orientation='h',
                title="Top 5 Genres",
                color=genre_counts.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                yaxis={'categoryorder': 'total ascending'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Rating distribution
            rating_counts = df['Rating'].value_counts().head(5)
            fig = px.pie(
                rating_counts,
                names=rating_counts.index,
                title="Rating Distribution",
                color_discrete_sequence=px.colors.sequential.Reds
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Custom Reports Section
    elif selected == "📊 Custom Reports":
        st.markdown(create_section_header("📊 Custom Reports"), unsafe_allow_html=True)
        
        # Report configuration
        st.markdown("### 📋 Report Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            report_type = st.selectbox("Report Type", [
                "Content Overview",
                "Genre Analysis", 
                "Country Analysis",
                "Time-based Analysis",
                "Rating Analysis",
                "Custom Analysis"
            ])
            
            include_charts = st.checkbox("Include Charts", value=True)
            include_data = st.checkbox("Include Raw Data", value=False)
        
        with col2:
            date_range = st.date_input("Date Range", value=[df['Release_Date'].min(), df['Release_Date'].max()])
            countries_filter = st.multiselect("Countries", df['Country'].unique())
        
        # Generate report
        if st.button("📊 Generate Report", type="primary"):
            with st.spinner("Generating report..."):
                # Filter data based on selections
                filtered_data = df.copy()
                
                if countries_filter:
                    filtered_data = filtered_data[filtered_data['Country'].isin(countries_filter)]
                
                # Generate report based on type
                if report_type == "Content Overview":
                    st.markdown("### 📊 Content Overview Report")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Total Content", len(filtered_data))
                    with col2:
                        st.metric("Movies", len(filtered_data[filtered_data['Category'] == 'Movie']))
                    with col3:
                        st.metric("TV Shows", len(filtered_data[filtered_data['Category'] == 'TV Show']))
                    with col4:
                        st.metric("Countries", filtered_data['Country'].nunique())
                    
                    if include_charts:
                        # Content distribution chart
                        fig = px.pie(
                            filtered_data,
                            names='Category',
                            title="Content Distribution",
                            color_discrete_sequence=['#e50914', '#b81d13']
                        )
                        fig.update_layout(
                            plot_bgcolor='rgba(0,0,0,0)',
                            paper_bgcolor='rgba(0,0,0,0)',
                            font_color='white',
                            title_font_color='white'
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif report_type == "Genre Analysis":
                    st.markdown("### 🎭 Genre Analysis Report")
                    
                    # Genre breakdown
                    genre_counts = filtered_data['Genres'].str.split(',').explode().str.strip().value_counts().head(10)
                    
                    fig = px.bar(
                        x=genre_counts.values,
                        y=genre_counts.index,
                        orientation='h',
                        title="Top 10 Genres",
                        color=genre_counts.values,
                        color_continuous_scale='Reds'
                    )
                    fig.update_layout(
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)',
                        font_color='white',
                        title_font_color='white',
                        yaxis={'categoryorder': 'total ascending'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                elif report_type == "Country Analysis":
                    st.markdown("### 🌍 Country Analysis Report")
                    
                    country_counts = filtered_data['Country'].value_counts().head(15)
                    
                    fig = px.bar(
                        x=country_counts.values,
                        y=country_counts.index,
                        orientation='h',
                        title="Top 15 Countries by Content Count",
                        color=country_counts.values,
                        color_continuous_scale='Reds'
                    )
                    fig.update_layout(
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)',
                        font_color='white',
                        title_font_color='white',
                        yaxis={'categoryorder': 'total ascending'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                # Include raw data if requested
                if include_data:
                    st.markdown("### 📋 Raw Data")
                    st.dataframe(filtered_data.head(100), use_container_width=True)
                
                # Download button
                csv = filtered_data.to_csv(index=False)
                st.download_button(
                    label="📥 Download Report as CSV",
                    data=csv,
                    file_name=f"netflix_report_{report_type.lower().replace(' ', '_')}.csv",
                    mime="text/csv"
                )
        
        # Report templates
        st.markdown("### 📄 Report Templates")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Executive Summary"):
                st.info("Executive summary template would generate a high-level overview suitable for management presentations.")
        
        with col2:
            if st.button("📈 Trend Analysis"):
                st.info("Trend analysis template would focus on temporal patterns and growth trends.")
        
        with col3:
            if st.button("🎯 Strategic Report"):
                st.info("Strategic report template would provide actionable insights and recommendations.")
    
    # Content Compare Section
    elif selected == "⚖️ Content Compare":
        st.markdown(create_section_header("⚖️ Content Comparison Tool"), unsafe_allow_html=True)
        
        st.markdown("### 🎬 Compare Two Content Items")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📺 Content 1")
            content1_search = st.text_input("Search Content 1", placeholder="Type title...", key="compare1")
            if content1_search:
                content1_results = df[df['Title'].str.contains(content1_search, case=False, na=False)]
                if len(content1_results) > 0:
                    content1_selection = st.selectbox("Select Content 1", content1_results['Title'].tolist(), key="select1")
                    content1 = content1_results[content1_results['Title'] == content1_selection].iloc[0]
                else:
                    st.warning("No content found")
                    content1 = None
            else:
                content1 = None
        
        with col2:
            st.markdown("#### 📺 Content 2")
            content2_search = st.text_input("Search Content 2", placeholder="Type title...", key="compare2")
            if content2_search:
                content2_results = df[df['Title'].str.contains(content2_search, case=False, na=False)]
                if len(content2_results) > 0:
                    content2_selection = st.selectbox("Select Content 2", content2_results['Title'].tolist(), key="select2")
                    content2 = content2_results[content2_results['Title'] == content2_selection].iloc[0]
                else:
                    st.warning("No content found")
                    content2 = None
            else:
                content2 = None
        
        # Comparison display
        if content1 is not None and content2 is not None:
            st.markdown("### 📊 Comparison Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                <div class="insight-box slide-in-left">
                    <h4 style="color: #e50914;">{content1['Title']}</h4>
                    <p><strong>Type:</strong> {content1['Category']}</p>
                    <p><strong>Rating:</strong> {content1['Rating']}</p>
                    <p><strong>Country:</strong> {content1['Country']}</p>
                    <p><strong>Duration:</strong> {content1['Duration']}</p>
                    <p><strong>Director:</strong> {content1['Director'][:50]}...</p>
                    <p><strong>Genres:</strong> {content1['Genres']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="insight-box slide-in-right">
                    <h4 style="color: #e50914;">{content2['Title']}</h4>
                    <p><strong>Type:</strong> {content2['Category']}</p>
                    <p><strong>Rating:</strong> {content2['Rating']}</p>
                    <p><strong>Country:</strong> {content2['Country']}</p>
                    <p><strong>Duration:</strong> {content2['Duration']}</p>
                    <p><strong>Director:</strong> {content2['Director'][:50]}...</p>
                    <p><strong>Genres:</strong> {content2['Genres']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Comparison metrics
            st.markdown("### 📈 Comparison Metrics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                same_type = "✅" if content1['Category'] == content2['Category'] else "❌"
                st.metric("Same Type", same_type)
            
            with col2:
                same_rating = "✅" if content1['Rating'] == content2['Rating'] else "❌"
                st.metric("Same Rating", same_rating)
            
            with col3:
                same_country = "✅" if content1['Country'] == content2['Country'] else "❌"
                st.metric("Same Country", same_country)
            
            with col4:
                same_genre = "✅" if any(genre in content2['Genres'] for genre in content1['Genres'].split(',')) else "❌"
                st.metric("Shared Genres", same_genre)
    
    # Advanced Analytics Section
    elif selected == "🎪 Advanced Analytics":
        st.markdown(create_section_header("🎪 Advanced Analytics"), unsafe_allow_html=True)
        
        st.markdown("### 📊 Advanced Data Insights")
        
        # Content popularity analysis
        st.markdown("#### 🎯 Content Popularity Analysis")
        
        # Duration vs Rating analysis
        movies_df = df[df['Category'] == 'Movie'].copy()
        movies_df = movies_df.dropna(subset=['Duration_Minutes', 'Rating'])
        
        if len(movies_df) > 0:
            fig = px.scatter(
                movies_df,
                x='Duration_Minutes',
                y='Rating',
                color='Country',
                title="Movie Duration vs Rating Analysis",
                hover_data=['Title', 'Director']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Genre correlation analysis
        st.markdown("#### 🎭 Genre Correlation Analysis")
        
        # Extract genres and create correlation matrix
        genre_data = df['Genres'].str.split(',').explode().str.strip()
        genre_counts = genre_data.value_counts().head(10)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.treemap(
                genre_counts,
                values=genre_counts.values,
                names=genre_counts.index,
                title="Genre Distribution Treemap",
                color=genre_counts.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Country content distribution
            country_counts = df['Country'].value_counts().head(8)
            fig = px.sunburst(
                df.head(1000),  # Limit for performance
                path=['Country', 'Category'],
                title="Country-Category Distribution",
                color_discrete_sequence=px.colors.sequential.Reds
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Predictive insights
        st.markdown("#### 🔮 Predictive Insights")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="insight-box glow">
                <h4 style="color: #e50914;">📈 Growth Trend</h4>
                <p>Content releases show a <strong>+15%</strong> year-over-year growth trend, indicating Netflix's aggressive expansion strategy.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box glow">
                <h4 style="color: #e50914;">🎯 Market Opportunity</h4>
                <p>Underrepresented genres like <strong>Documentaries</strong> and <strong>Sci-Fi</strong> present significant growth opportunities.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="insight-box glow">
                <h4 style="color: #e50914;">🌍 Global Expansion</h4>
                <p>International content represents <strong>63%</strong> of the catalog, showing strong global diversification.</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Interactive Games Section
    elif selected == "🎮 Interactive Games":
        st.markdown(create_section_header("🎮 Interactive Games"), unsafe_allow_html=True)
        
        st.markdown("### 🎯 Netflix Content Games")
        
        # Game selection
        game_type = st.selectbox("Choose a Game", [
            "🎬 Content Quiz",
            "🎯 Guess the Rating", 
            "🌍 Country Challenge",
            "🎭 Genre Match",
            "📊 Statistics Challenge"
        ])
        
        if game_type == "🎬 Content Quiz":
            st.markdown("#### 🎬 Content Quiz")
            st.markdown("Test your knowledge of Netflix content!")
            
            # Random content quiz
            if st.button("🎲 Start New Quiz", key="quiz_start"):
                quiz_content = df.sample(1).iloc[0]
                st.session_state.quiz_content = quiz_content
                st.session_state.quiz_answered = False
            
            if 'quiz_content' in st.session_state:
                content = st.session_state.quiz_content
                
                st.markdown(f"### 🎬 **{content['Title']}**")
                st.markdown(f"**Description:** {content['Description'][:200]}...")
                
                # Quiz questions
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**What is the rating?**")
                    rating_options = ['TV-MA', 'TV-14', 'TV-PG', 'R', 'PG-13', 'PG']
                    selected_rating = st.selectbox("Choose rating:", rating_options, key="rating_quiz")
                
                with col2:
                    st.markdown("**What country is it from?**")
                    country_options = ['United States', 'India', 'United Kingdom', 'Canada', 'Japan', 'South Korea']
                    selected_country = st.selectbox("Choose country:", country_options, key="country_quiz")
                
                if st.button("✅ Submit Answer", key="submit_quiz"):
                    score = 0
                    if selected_rating == content['Rating']:
                        score += 1
                        st.success("✅ Correct rating!")
                    else:
                        st.error(f"❌ Wrong rating! Correct answer: {content['Rating']}")
                    
                    if selected_country == content['Country']:
                        score += 1
                        st.success("✅ Correct country!")
                    else:
                        st.error(f"❌ Wrong country! Correct answer: {content['Country']}")
                    
                    st.markdown(f"### 🎯 Score: {score}/2")
                    
                    if score == 2:
                        st.balloons()
                        st.success("🎉 Perfect! You're a Netflix expert!")
        
        elif game_type == "🎯 Guess the Rating":
            st.markdown("#### 🎯 Guess the Rating")
            st.markdown("Can you guess the rating of random content?")
            
            if st.button("🎲 New Challenge", key="rating_challenge"):
                challenge_content = df.sample(1).iloc[0]
                st.session_state.challenge_content = challenge_content
            
            if 'challenge_content' in st.session_state:
                content = st.session_state.challenge_content
                
                st.markdown(f"### 🎬 **{content['Title']}**")
                st.markdown(f"**Type:** {content['Category']}")
                st.markdown(f"**Country:** {content['Country']}")
                st.markdown(f"**Duration:** {content['Duration']}")
                
                guessed_rating = st.selectbox("What's the rating?", 
                    ['TV-MA', 'TV-14', 'TV-PG', 'R', 'PG-13', 'PG', 'G'], key="guess_rating")
                
                if st.button("🎯 Make Guess", key="make_guess"):
                    if guessed_rating == content['Rating']:
                        st.success("🎉 Correct! You guessed it!")
                        st.balloons()
                    else:
                        st.error(f"❌ Wrong! The rating is: {content['Rating']}")
        
        elif game_type == "🌍 Country Challenge":
            st.markdown("#### 🌍 Country Challenge")
            st.markdown("Match content to their countries!")
            
            # Country matching game
            if st.button("🌍 Start Challenge", key="country_challenge_btn"):
                sample_content = df.sample(5)
                st.session_state.country_challenge_data = sample_content
            
            if 'country_challenge_data' in st.session_state:
                challenge_data = st.session_state.country_challenge_data
                
                st.markdown("**Match each title to its country:**")
                
                for i, (_, content) in enumerate(challenge_data.iterrows()):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"{i+1}. **{content['Title']}**")
                    
                    with col2:
                        country_guess = st.selectbox(f"Country {i+1}:", 
                            ['United States', 'India', 'United Kingdom', 'Canada', 'Japan', 'South Korea', 'France', 'Germany'],
                            key=f"country_guess_{i}")
                    
                    if country_guess == content['Country']:
                        st.success("✅ Correct!")
                    else:
                        st.error(f"❌ Wrong! It's from {content['Country']}")
        
        elif game_type == "🎭 Genre Match":
            st.markdown("#### 🎭 Genre Match")
            st.markdown("Identify the genre of random content!")
            
            if st.button("🎭 Start Genre Game", key="genre_game"):
                genre_content = df.sample(1).iloc[0]
                st.session_state.genre_content = genre_content
            
            if 'genre_content' in st.session_state:
                content = st.session_state.genre_content
                
                st.markdown(f"### 🎬 **{content['Title']}**")
                st.markdown(f"**Description:** {content['Description'][:150]}...")
                
                # Extract possible genres
                all_genres = df['Genres'].str.split(',').explode().str.strip().unique()
                genre_options = sorted([g for g in all_genres if g and len(g) > 3])[:10]
                
                guessed_genre = st.selectbox("What's the main genre?", genre_options, key="guess_genre")
                
                if st.button("🎭 Submit Genre", key="submit_genre"):
                    if guessed_genre in content['Genres']:
                        st.success("🎉 Correct genre!")
                        st.balloons()
                    else:
                        st.error(f"❌ Wrong! The genres are: {content['Genres']}")
        
        elif game_type == "📊 Statistics Challenge":
            st.markdown("#### 📊 Statistics Challenge")
            st.markdown("Test your knowledge of Netflix statistics!")
            
            # Statistics quiz
            questions = [
                {
                    "question": "What percentage of content is Movies?",
                    "options": ["60%", "69%", "75%", "80%"],
                    "correct": "69%"
                },
                {
                    "question": "Which country has the most content?",
                    "options": ["India", "United States", "United Kingdom", "Canada"],
                    "correct": "United States"
                },
                {
                    "question": "What is the most common rating?",
                    "options": ["TV-14", "TV-MA", "TV-PG", "R"],
                    "correct": "TV-MA"
                }
            ]
            
            if st.button("📊 Start Statistics Quiz", key="stats_quiz"):
                st.session_state.current_question = 0
                st.session_state.score = 0
            
            if 'current_question' in st.session_state:
                q_idx = st.session_state.current_question
                if q_idx < len(questions):
                    q = questions[q_idx]
                    
                    st.markdown(f"### Question {q_idx + 1}: {q['question']}")
                    
                    selected_answer = st.selectbox("Your answer:", q['options'], key=f"answer_{q_idx}")
                    
                    if st.button("Submit Answer", key=f"submit_{q_idx}"):
                        if selected_answer == q['correct']:
                            st.success("✅ Correct!")
                            st.session_state.score += 1
                        else:
                            st.error(f"❌ Wrong! Correct answer: {q['correct']}")
                        
                        st.session_state.current_question += 1
                        
                        if st.session_state.current_question >= len(questions):
                            st.markdown(f"### 🎯 Final Score: {st.session_state.score}/{len(questions)}")
                            if st.session_state.score == len(questions):
                                st.balloons()
                                st.success("🎉 Perfect score! You're a Netflix statistics expert!")
    
    # AI Insights Section
    elif selected == "🤖 AI Insights":
        st.markdown(create_section_header("🤖 AI-Powered Insights"), unsafe_allow_html=True)
        
        st.markdown("### 🧠 Intelligent Content Analysis")
        
        # AI-powered content insights
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎯 Content Sentiment Analysis")
            
            # Analyze content descriptions for sentiment
            sample_content = df.sample(10)
            
            sentiments = []
            for _, content in sample_content.iterrows():
                description = str(content['Description']).lower()
                positive_words = ['amazing', 'brilliant', 'excellent', 'fantastic', 'wonderful', 'great', 'love', 'best']
                negative_words = ['terrible', 'awful', 'bad', 'horrible', 'worst', 'hate', 'disappointing']
                
                pos_count = sum(1 for word in positive_words if word in description)
                neg_count = sum(1 for word in negative_words if word in description)
                
                if pos_count > neg_count:
                    sentiment = "Positive"
                elif neg_count > pos_count:
                    sentiment = "Negative"
                else:
                    sentiment = "Neutral"
                
                sentiments.append(sentiment)
            
            sentiment_counts = pd.Series(sentiments).value_counts()
            
            fig = px.pie(
                sentiment_counts,
                names=sentiment_counts.index,
                title="Content Sentiment Distribution",
                color_discrete_sequence=['#00ff00', '#ff0000', '#ffff00']
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("#### 🔮 Predictive Analytics")
            
            # Content trend prediction
            yearly_counts = df.groupby('Year').size()
            
            # Simple trend prediction
            recent_years = yearly_counts.tail(3)
            avg_growth = recent_years.pct_change().mean()
            
            predicted_2022 = yearly_counts.iloc[-1] * (1 + avg_growth)
            predicted_2023 = predicted_2022 * (1 + avg_growth)
            
            st.markdown("""
            <div class="insight-box glow">
                <h4 style="color: #e50914;">📈 Growth Prediction</h4>
                <p><strong>2022:</strong> ~{:.0f} titles</p>
                <p><strong>2023:</strong> ~{:.0f} titles</p>
                <p><strong>Growth Rate:</strong> {:.1f}% annually</p>
            </div>
            """.format(predicted_2022, predicted_2023, avg_growth * 100), unsafe_allow_html=True)
        
        # AI-powered recommendations
        st.markdown("#### 🎯 AI Content Recommendations")
        
        # Machine learning-style recommendations
        user_preferences = st.multiselect(
            "Select your preferences:",
            ["Action", "Comedy", "Drama", "Horror", "Sci-Fi", "Documentary", "Romance", "Thriller"],
            key="ai_preferences"
        )
        
        if user_preferences:
            # Find content matching preferences
            matching_content = df[df['Genres'].str.contains('|'.join(user_preferences), case=False, na=False)]
            
            if len(matching_content) > 0:
                # AI scoring based on multiple factors
                ai_scores = []
                for _, content in matching_content.head(20).iterrows():
                    score = 0
                    
                    # Genre match score
                    genre_match = sum(1 for pref in user_preferences if pref.lower() in content['Genres'].lower())
                    score += genre_match * 10
                    
                    # Rating score
                    rating_scores = {'TV-MA': 5, 'TV-14': 4, 'TV-PG': 3, 'R': 4, 'PG-13': 3, 'PG': 2}
                    score += rating_scores.get(content['Rating'], 2)
                    
                    # Country diversity bonus
                    if content['Country'] != 'United States':
                        score += 2
                    
                    ai_scores.append(score)
                
                matching_content = matching_content.head(20).copy()
                matching_content['AI_Score'] = ai_scores
                top_recommendations = matching_content.nlargest(5, 'AI_Score')
                
                st.markdown("### 🎬 AI-Recommended Content")
                
                for i, (_, content) in enumerate(top_recommendations.iterrows(), 1):
                    st.markdown(f"""
                    <div class="insight-box slide-in-right" style="margin: 10px 0;">
                        <div style="display: flex; align-items: center;">
                            <div style="background: #e50914; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">{i}</div>
                            <div>
                                <h4 style="color: #e50914; margin: 0 0 5px 0;">{content['Title']}</h4>
                                <p style="color: #b3b3b3; margin: 0; font-size: 0.9rem;">
                                    <strong>{content['Category']}</strong> • {content['Rating']} • {content['Country']} • AI Score: {content['AI_Score']}
                                </p>
                                <p style="color: #e5e5e5; margin: 5px 0 0 0; font-size: 0.85rem;">
                                    {content['Description'][:100]}...
                                </p>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    
    # Real-time Analytics Section
    elif selected == "📱 Real-time Analytics":
        st.markdown(create_section_header("📱 Real-time Analytics"), unsafe_allow_html=True)
        
        st.markdown("### ⚡ Live Data Dashboard")
        
        # Real-time metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📊 Total Content", f"{len(df):,}", "↗️ +2.3%")
        
        with col2:
            st.metric("🎬 Movies", f"{len(df[df['Category'] == 'Movie']):,}", "↗️ +1.8%")
        
        with col3:
            st.metric("📺 TV Shows", f"{len(df[df['Category'] == 'TV Show']):,}", "↗️ +3.1%")
        
        with col4:
            st.metric("🌍 Countries", f"{df['Country'].nunique()}", "↗️ +1")
        
        # Live content feed
        st.markdown("#### 🔴 Live Content Feed")
        
        # Simulate real-time updates
        if st.button("🔄 Refresh Live Data", key="refresh_live"):
            st.rerun()
        
        # Show recent content (simulated)
        recent_content = df.sample(5)
        
        for _, content in recent_content.iterrows():
            st.markdown(f"""
            <div class="netflix-card fade-in" style="margin: 10px 0; padding: 15px; background: linear-gradient(135deg, #1a1a1a, #2d2d2d); border-radius: 10px; border-left: 4px solid #e50914;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <h4 style="color: #e50914; margin: 0 0 5px 0;">{content['Title']}</h4>
                        <p style="color: #b3b3b3; margin: 0; font-size: 0.9rem;">{content['Category']} • {content['Rating']} • {content['Country']}</p>
                    </div>
                    <div style="text-align: right;">
                        <span style="color: #00ff00; font-size: 0.8rem;">● LIVE</span>
                        <p style="color: #b3b3b3; margin: 0; font-size: 0.8rem;">Just added</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Performance metrics
        st.markdown("#### 📈 Performance Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Content popularity heatmap
            genre_popularity = df['Genres'].str.split(',').explode().str.strip().value_counts().head(8)
            
            fig = px.bar(
                x=genre_popularity.values,
                y=genre_popularity.index,
                orientation='h',
                title="Live Genre Popularity",
                color=genre_popularity.values,
                color_continuous_scale='Reds'
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white',
                title_font_color='white',
                yaxis={'categoryorder': 'total ascending'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Real-time user activity (simulated)
            st.markdown("#### 👥 User Activity")
            
            activities = [
                "User watched 'Stranger Things'",
                "User searched for 'Action Movies'",
                "User rated 'The Crown' 5 stars",
                "User added 'Money Heist' to watchlist",
                "User shared 'Squid Game' with friend"
            ]
            
            for activity in activities:
                st.markdown(f"""
                <div style="background: #1a1a1a; padding: 10px; border-radius: 5px; margin: 5px 0; border-left: 3px solid #e50914;">
                    <p style="color: #e5e5e5; margin: 0; font-size: 0.9rem;">{activity}</p>
                    <p style="color: #b3b3b3; margin: 0; font-size: 0.8rem;">2 minutes ago</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Content Creator Section
    elif selected == "🎨 Content Creator":
        st.markdown(create_section_header("🎨 Content Creator Studio"), unsafe_allow_html=True)
        
        st.markdown("### 🎬 Create Your Own Netflix Content")
        
        # Content creation form
        with st.form("content_creator_form"):
            st.markdown("#### 📝 Content Information")
            
            col1, col2 = st.columns(2)
            
            with col1:
                title = st.text_input("🎬 Title", placeholder="Enter content title...")
                category = st.selectbox("📺 Category", ["Movie", "TV Show"])
                rating = st.selectbox("⭐ Rating", ["TV-MA", "TV-14", "TV-PG", "R", "PG-13", "PG", "G"])
                country = st.selectbox("🌍 Country", sorted(df['Country'].unique().tolist()))
            
            with col2:
                director = st.text_input("🎭 Director", placeholder="Enter director name...")
                cast = st.text_input("👥 Cast", placeholder="Enter cast members...")
                duration = st.text_input("⏱️ Duration", placeholder="e.g., 120 min or 3 Seasons")
                genres = st.multiselect("🎭 Genres", 
                    ["Action", "Comedy", "Drama", "Horror", "Sci-Fi", "Documentary", "Romance", "Thriller", "Animation", "Fantasy"])
            
            description = st.text_area("📖 Description", placeholder="Enter content description...", height=100)
            
            submitted = st.form_submit_button("🎬 Create Content", type="primary")
            
            if submitted:
                if title and description:
                    # Create new content entry
                    new_content = {
                        'Show_Id': f'custom_{len(df) + 1}',
                        'Category': category,
                        'Title': title,
                        'Director': director,
                        'Cast': cast,
                        'Country': country,
                        'Release_Date': pd.Timestamp.now(),
                        'Rating': rating,
                        'Duration': duration,
                        'Type': ', '.join(genres),
                        'Description': description
                    }
                    
                    st.success("🎉 Content created successfully!")
                    
                    # Display created content
                    st.markdown("### 🎬 Your Created Content")
                    st.markdown(f"""
                    <div class="insight-box slide-in-right">
                        <h4 style="color: #e50914;">{title}</h4>
                        <p><strong>Category:</strong> {category}</p>
                        <p><strong>Rating:</strong> {rating}</p>
                        <p><strong>Country:</strong> {country}</p>
                        <p><strong>Duration:</strong> {duration}</p>
                        <p><strong>Director:</strong> {director}</p>
                        <p><strong>Cast:</strong> {cast}</p>
                        <p><strong>Genres:</strong> {', '.join(genres)}</p>
                        <p><strong>Description:</strong> {description}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Content analysis
                    st.markdown("### 📊 Content Analysis")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        # Genre popularity
                        genre_count = len(genres)
                        st.metric("Genre Count", genre_count)
                    
                    with col2:
                        # Rating analysis
                        rating_popularity = df['Rating'].value_counts()
                        rating_rank = rating_popularity.get(rating, 0)
                        st.metric("Rating Popularity", f"#{rating_popularity.rank()[rating]}")
                    
                    with col3:
                        # Country analysis
                        country_count = len(df[df['Country'] == country])
                        st.metric("Country Content", country_count)
                    
                    # Success prediction
                    st.markdown("### 🔮 Success Prediction")
                    
                    success_score = 0
                    if rating in ['TV-MA', 'TV-14']:
                        success_score += 20
                    if country == 'United States':
                        success_score += 15
                    if 'Drama' in genres:
                        success_score += 10
                    if 'Action' in genres:
                        success_score += 10
                    if len(description) > 100:
                        success_score += 5
                    
                    st.markdown(f"""
                    <div class="insight-box glow">
                        <h4 style="color: #e50914;">🎯 Success Score: {success_score}/100</h4>
                        <p>Based on Netflix's content patterns, your content has a <strong>{success_score}%</strong> chance of success!</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                else:
                    st.error("Please fill in at least the title and description!")
        
        # Content inspiration
        st.markdown("### 💡 Content Inspiration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎬 Trending Titles")
            trending_titles = df['Title'].value_counts().head(5)
            for title in trending_titles.index:
                st.write(f"• {title}")
        
        with col2:
            st.markdown("#### 🎭 Popular Genres")
            popular_genres = df['Genres'].str.split(',').explode().str.strip().value_counts().head(5)
            for genre in popular_genres.index:
                st.write(f"• {genre} ({popular_genres[genre]} titles)")

if __name__ == "__main__":
    main()
