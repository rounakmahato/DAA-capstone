import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from core.planner import plan
from core.benchmark import benchmark_sorting
from core.road_routing import get_osrm_route, RoadRoutingError

st.set_page_config(page_title="CourierX | Intelligent Planning", page_icon="🚚", layout="wide")
st.markdown("""
<style>
.block-container {padding-top:1.5rem; max-width:1500px;}
[data-testid="stMetric"] {background:#f4f7fb; padding:14px 18px; border-radius:12px; border:1px solid #e4eaf2;}
</style>
""", unsafe_allow_html=True)

DATA = Path(__file__).parent / "data"
def load_csv(name): return pd.read_csv(DATA/name)
if "parcels" not in st.session_state:
    st.session_state.parcels = load_csv("sample_parcels.csv")
if "locations" not in st.session_state:
    st.session_state.locations = load_csv("sample_locations.csv")

st.sidebar.title("🚚 CourierX")
page = st.sidebar.radio("Navigation", ["Overview", "Parcel & Location Data", "Packing & Route Planner", "Algorithm Lab", "About"])
st.sidebar.caption("Intelligent Courier Planning Prototype")

st.title("CourierX")
st.caption("Parcel selection • Route planning • Algorithm performance")

if page == "Overview":
    parcels = st.session_state.parcels
    locs = st.session_state.locations
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Parcels", len(parcels)); c2.metric("Delivery points", max(0,len(locs)-1))
    c3.metric("Total weight", f"{parcels.weight.sum():.1f} kg")
    c4.metric("Priority levels", parcels.priority.nunique())
    st.subheader("Planning workflow")
    st.markdown("**1. Validate → 2. Sort → 3. Pack with DP → 4. Build weighted graph → 5. Route with NN + 2-opt**")
    st.info("Open **Packing & Route Planner** to run the integrated prototype.")
    st.subheader("Parcel priority distribution")
    st.plotly_chart(go.Figure(go.Pie(labels=parcels.priority.value_counts().index,
        values=parcels.priority.value_counts().values, hole=.45)).update_layout(height=350), use_container_width=True)
    st.subheader("Delivery locations")
    st.dataframe(locs, use_container_width=True, hide_index=True)

elif page == "Parcel & Location Data":
    st.subheader("Parcel data")
    st.caption("Edit the table or upload a CSV with matching columns.")
    uploaded = st.file_uploader("Upload parcels CSV", type=["csv"])
    if uploaded:
        try:
            st.session_state.parcels = pd.read_csv(uploaded)
            st.success("Parcel dataset loaded.")
        except Exception as e: st.error(f"Could not read CSV: {e}")
    edited = st.data_editor(st.session_state.parcels, num_rows="dynamic", use_container_width=True, key="parcel_editor")
    if st.button("Save parcel changes"): st.session_state.parcels = edited; st.success("Saved in this session.")
    st.download_button("Download parcels CSV", st.session_state.parcels.to_csv(index=False), "parcels.csv", "text/csv")
    st.divider()
    st.subheader("Delivery locations")
    up2 = st.file_uploader("Upload locations CSV", type=["csv"], key="loc_upload")
    if up2:
        try: st.session_state.locations = pd.read_csv(up2); st.success("Locations loaded.")
        except Exception as e: st.error(f"Could not read CSV: {e}")
    edited_l = st.data_editor(st.session_state.locations, num_rows="dynamic", use_container_width=True, key="location_editor")
    if st.button("Save location changes"): st.session_state.locations = edited_l; st.success("Saved in this session.")
    st.download_button("Download locations CSV", st.session_state.locations.to_csv(index=False), "locations.csv", "text/csv")

elif page == "Packing & Route Planner":
    st.subheader("Vehicle configuration")
    locs = st.session_state.locations
    depot_options = locs.location_id.astype(str).tolist()
    a,b,c,d = st.columns(4)
    depot = a.selectbox("Depot", depot_options, index=0)
    weight_cap = b.number_input("Weight capacity (kg)", min_value=1.0, value=100.0, step=5.0)
    volume_cap = c.number_input("Volume capacity", min_value=1.0, value=100.0, step=5.0)
    speed = d.number_input("Average speed (km/h)", min_value=1.0, value=30.0, step=5.0)
    use_road_api = st.checkbox("Trace route on real road maps (OSRM + OpenStreetMap)", value=True,
                               help="Requires internet access; uses the public OSRM demo routing service.")
    if st.button("⚡ Generate optimized plan", type="primary", use_container_width=True):
        try:
            result = plan(st.session_state.parcels.to_dict("records"), locs.to_dict("records"),
                         str(depot), weight_cap, volume_cap, speed)
            st.session_state.plan_result = result
        except Exception as e: st.error(f"Planning failed: {e}")
    if "plan_result" in st.session_state:
        r = st.session_state.plan_result; pack = r["packing"]
        st.subheader("Planning results")
        m1,m2,m3,m4 = st.columns(4)
        m1.metric("Selected parcels", len(pack.selected)); m2.metric("Rejected parcels", len(pack.rejected))
        m3.metric("Route distance", f'{r["final_distance"]:.2f} km')
        m4.metric("Packing utility", pack.utility)
        p1,p2 = st.columns(2)
        with p1:
            st.markdown("#### Packing plan")
            st.write(f"Weight: **{pack.total_weight:.1f}/{pack.weight_capacity:.1f} kg**")
            st.write(f"Volume: **{pack.total_volume:.1f}/{pack.volume_capacity:.1f}**")
            st.progress(min(1.0, pack.total_weight/pack.weight_capacity))
            st.dataframe(pd.DataFrame(pack.selected), use_container_width=True, hide_index=True)
        with p2:
            st.markdown("#### Ordered delivery route")
            route_df = pd.DataFrame({"Stop": range(len(r["route"])), "Location ID": r["route"],
                "Location": [r["locations"][x]["name"] for x in r["route"]]})
            st.dataframe(route_df, use_container_width=True, hide_index=True)
            st.write(f"Initial NN distance: **{r['initial_distance']:.2f} km**")
            improvement = (r["initial_distance"]-r["final_distance"])/r["initial_distance"]*100 if r["initial_distance"] else 0
            st.write(f"2-opt improvement: **{improvement:.2f}%**")
            st.write(f"Estimated driving time: **{r['estimated_hours']:.2f} hours** (distance / configured average speed)")
        route_locs = [r["locations"][x] for x in r["route"]]
        road_result = None
        if use_road_api and len(route_locs) >= 2:
            try:
                with st.spinner("Fetching road-following route from OSRM..."):
                    road_result = get_osrm_route(route_locs)
                st.success(f"Road distance: {road_result['distance_km']:.2f} km · OSRM driving estimate: {road_result['duration_minutes']:.0f} min")
            except RoadRoutingError as exc:
                st.warning(f"Road API unavailable; showing straight-line route instead. {exc}")
        fig = go.Figure()
        if road_result:
            coords = road_result["coordinates"]
            fig.add_trace(go.Scattermapbox(
                lat=[p[1] for p in coords], lon=[p[0] for p in coords],
                mode="lines", line={"width":4}, name="Road-network route"))
        fig.add_trace(go.Scattermapbox(
            lat=[float(x["latitude"]) for x in route_locs],
            lon=[float(x["longitude"]) for x in route_locs], mode="markers+text",
            text=[str(x["name"]) for x in route_locs], textposition="top right",
            marker={"size":10}, name="Delivery stops"))
        fig.update_layout(mapbox={"style":"open-street-map","zoom":10,
            "center":{"lat":sum(float(x["latitude"]) for x in route_locs)/len(route_locs),
                      "lon":sum(float(x["longitude"]) for x in route_locs)/len(route_locs)}},
            margin={"l":0,"r":0,"t":10,"b":0}, height=500)
        st.plotly_chart(fig, use_container_width=True)
        if road_result:
            st.caption("The stop order comes from Nearest Neighbor + 2-opt; OSRM traces that fixed order along real roads. It does not optimize the stop order.")
        else:
            st.caption("Without road API results, this is a straight-line route visualization.")
        st.subheader("Algorithm execution time")
        timing = pd.DataFrame([{"Algorithm":k.replace("_"," ").title(),"Seconds":v} for k,v in r["timings"].items()])
        st.bar_chart(timing.set_index("Algorithm"))
        st.download_button("Download planning summary JSON",
            pd.Series({"route":r["route"],"distance_km":r["final_distance"],
            "selected_parcels":[p["parcel_id"] for p in pack.selected],
            "timings":r["timings"]}).to_json(), "planning_summary.json", "application/json")

elif page == "Algorithm Lab":
    st.subheader("Sorting benchmark")
    st.caption("Uses seeded synthetic data; results are measured locally, not hardcoded.")
    if st.button("Run sorting benchmark"):
        with st.spinner("Benchmarking..."):
            df = pd.DataFrame(benchmark_sorting())
            st.session_state.benchmark = df
    if "benchmark" in st.session_state:
        df = st.session_state.benchmark
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.line_chart(df.pivot(index="input_size", columns="algorithm", values="avg_seconds"))
    st.subheader("Algorithm complexity")
    st.table(pd.DataFrame([
        ["Merge Sort","O(n log n)","O(n)"],
        ["Insertion Sort","O(n²) worst; O(n) best","O(1) auxiliary"],
        ["2D 0/1 Knapsack DP","O(nWV)","O(WV)"],
        ["Dijkstra with heap","O((V+E) log V)","O(V+E)"],
        ["Nearest Neighbor","O(k²)","O(k)"],
        ["2-opt","O(k²) per pass","O(k)"]
    ], columns=["Algorithm","Time","Space"]))

else:
    st.subheader("About this prototype")
    st.markdown("""
    **CourierX** is an academic courier-planning prototype integrating:
    - Stable Merge Sort for parcel priority ordering
    - 0/1 Knapsack dynamic programming with discretized weight and volume
    - Dijkstra shortest paths on a distance-weighted graph
    - Nearest Neighbor plus 2-opt route approximation

    Route optimization is heuristic and does not guarantee the globally optimal Traveling Salesperson route.
    Estimated travel time is a simplified distance/speed estimate; it excludes traffic, service times, and road-network routing.
    """)
