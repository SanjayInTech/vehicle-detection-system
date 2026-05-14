import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
import os

# Page Config
st.set_page_config(
    page_title="Vehicle Detection Analytics",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .reportview-container {
        background: #0f1115;
    }
    .metric-card {
        background-color: #1e2129;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        text-align: center;
        border-left: 5px solid #00f2fe;
    }
    .metric-value {
        font-size: 36px;
        font-weight: bold;
        color: #ffffff;
    }
    .metric-label {
        font-size: 14px;
        color: #a0aec0;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🚗 Live Vehicle Traffic Analytics")
st.markdown("Real-time telemetry and classification dashboard for the computer vision tracking system.")

DATA_FILE = "vehicle_data.csv"

# Function to read data safely
@st.cache_data(ttl=2)  # Update very frequently
def load_data():
    if not os.path.exists(DATA_FILE) or os.stat(DATA_FILE).st_size == 0:
        return pd.DataFrame(columns=["Timestamp", "ID", "Class", "Color", "Speed_kmh", "Lane", "Direction"])
    try:
        df = pd.read_csv(DATA_FILE)
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        return df
    except Exception as e:
        st.error(f"Error reading real-time data: {e}")
        return pd.DataFrame()

# Auto-refresh mechanism (runs load_data continuously)
placeholder = st.empty()

while True:
    df = load_data()
    
    with placeholder.container():
        if df.empty:
            st.warning("⏱️ Awaiting stream data from main.py... Please start the detection script.")
        else:
            # --- TOP LEVEL METRICS ---
            total_vehicles = len(df)
            avg_speed = df['Speed_kmh'].mean()
            if pd.isna(avg_speed): avg_speed = 0
            
            cars_count = len(df[df['Class'] == 'Car'])
            trucks_count = len(df[df['Class'] == 'Truck'])
            
            m1, m2, m3, m4 = st.columns(4)
            
            with m1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Total Vehicles</div>
                    <div class="metric-value">{total_vehicles}</div>
                </div>
                """, unsafe_allow_html=True)
            with m2:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #4facfe;">
                    <div class="metric-label">Average Speed (km/h)</div>
                    <div class="metric-value">{avg_speed:.1f}</div>
                </div>
                """, unsafe_allow_html=True)
            with m3:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #f093fb;">
                    <div class="metric-label">Total Cars</div>
                    <div class="metric-value">{cars_count}</div>
                </div>
                """, unsafe_allow_html=True)
            with m4:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #f5576c;">
                    <div class="metric-label">Total Trucks</div>
                    <div class="metric-value">{trucks_count}</div>
                </div>
                """, unsafe_allow_html=True)
                
            st.write("---")
            
            # --- CHARTS ROW 1 ---
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("Traffic Volume Over Time (Cumulative)")
                # Resample by 5 seconds to show a trend line
                if not df.empty:
                    df['Second'] = df['Timestamp'].dt.floor('5S')
                    time_series = df.groupby('Second').size().cumsum().reset_index(name='Total Vehicles')
                    
                    fig_time = px.line(time_series, x='Second', y='Total Vehicles', 
                                    template="plotly_dark",
                                    color_discrete_sequence=['#00f2fe'])
                    fig_time.update_layout(height=350, margin=dict(l=20, r=20, t=30, b=20))
                    st.plotly_chart(fig_time, use_container_width=True)
            
            with col2:
                st.subheader("Lane Utilization")
                if not df.empty:
                    lane_counts = df['Lane'].value_counts().reset_index()
                    lane_counts.columns = ['Lane', 'Count']
                    fig_pie = px.pie(lane_counts, values='Count', names='Lane', hole=0.4,
                                     template="plotly_dark", 
                                     color_discrete_sequence=px.colors.sequential.Tealgrn)
                    fig_pie.update_layout(height=350, margin=dict(l=20, r=20, t=30, b=20))
                    st.plotly_chart(fig_pie, use_container_width=True)

            # --- CHARTS ROW 2 ---
            col3, col4 = st.columns(2)
            
            with col3:
                st.subheader("Average Speed by Vehicle Class")
                if not df.empty:
                    speed_dist = df.groupby('Class')['Speed_kmh'].mean().reset_index()
                    fig_bar = px.bar(speed_dist, x='Class', y='Speed_kmh', 
                                     color='Class',
                                     template="plotly_dark",
                                     color_discrete_map={"Car": "#00f2fe", "Truck": "#f5576c"})
                    fig_bar.update_layout(height=300, margin=dict(l=20, r=20, t=30, b=20))
                    st.plotly_chart(fig_bar, use_container_width=True)

            with col4:
                st.subheader("Detected Vehicle Colors")
                if not df.empty:
                    color_counts = df['Color'].value_counts().reset_index()
                    color_counts.columns = ['Color', 'Count']
                    
                    # Map actual colors to bar chart colors
                    color_map = {
                        "White": "#ffffff", "Black": "#333333", "Silver/Grey": "#C0C0C0",
                        "Red": "#ff4b4b", "Blue": "#4b7bff", "Green": "#4bff5a",
                        "Yellow/Orange": "#ffba4b", "Unknown": "#8c8c8c"
                    }
                    
                    fig_colors = px.bar(color_counts, x='Color', y='Count',
                                       template="plotly_dark",
                                       color='Color', color_discrete_map=color_map)
                    fig_colors.update_layout(showlegend=False, height=300, margin=dict(l=20, r=20, t=30, b=20))
                    st.plotly_chart(fig_colors, use_container_width=True)
                    
            # --- DATA TABLE ---
            st.subheader("Recent Detections Log")
            st.dataframe(df.sort_values(by="Timestamp", ascending=False).head(10), use_container_width=True)

    # Re-run after 2 seconds for live effect
    time.sleep(2)
    st.cache_data.clear()
