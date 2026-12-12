
def calculate_ratio(resource):
    """Calculate the value gained per unit of capacity."""
    return resource["value"] / resource["weight"]


def fractional_knapsack(resources, capacity, strategy="ratio"):
    """
    Solve the Fractional Knapsack problem using a greedy strategy.

    Strategies:
    1. ratio: Highest value/weight ratio
    2. value: Highest total value
    3. weight: Lowest weight
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if strategy not in ("ratio", "value", "weight"):
        raise ValueError("Invalid strategy.")

    for resource in resources:
        if resource["weight"] <= 0:
            raise ValueError("Resource weight must be positive.")
        if resource["value"] < 0:
            raise ValueError("Resource value cannot be negative.")

    # Sort resources according to the selected strategy
    if strategy == "ratio":
        sorted_resources = sorted(
            resources,
            key=calculate_ratio,
            reverse=True
        )

    elif strategy == "value":
        sorted_resources = sorted(
            resources,
            key=lambda resource: resource["value"],
            reverse=True
        )

    else:
        sorted_resources = sorted(
            resources,
            key=lambda resource: resource["weight"]
        )

    remaining_capacity = capacity
    total_value = 0
    selected_resources = []

    for resource in sorted_resources:

        if remaining_capacity == 0:
            break

        taken_weight = min(
            resource["weight"],
            remaining_capacity
        )

        fraction = taken_weight / resource["weight"]

        gained_value = resource["value"] * fraction

        selected_resources.append({
            "name": resource["name"],
            "taken_weight": taken_weight,
            "fraction": fraction,
            "gained_value": gained_value
        })

        total_value += gained_value
        remaining_capacity -= taken_weight

    return {
        "selected_resources": selected_resources,
        "total_value": total_value,
        "used_capacity": capacity - remaining_capacity,
        "remaining_capacity": remaining_capacity
    }

import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from Case_2.fractional_knapsack import fractional_knapsack

st.set_page_config(
    page_title="Fractional Knapsack | PortNexus",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #071521;
    color: #EAF4F8;
}
.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}
h1, h2, h3 {
    color: #EAF4F8 !important;
}
.metric-card {
    background: #102638;
    border: 1px solid #1D465A;
    padding: 20px;
    border-radius: 12px;
}
.stButton > button {
    background: #20C9D8;
    color: #061521;
    border: none;
    font-weight: bold;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

st.title("⚡ Fractional Knapsack Optimization")
st.caption("Smart resource allocation using Greedy Algorithms")

st.markdown("---")

# -------------------------------
# INPUT SECTION
# -------------------------------

st.subheader("Resource Configuration")

if "fractional_resources" not in st.session_state:
    st.session_state.fractional_resources = [
        {"name": "Diesel A", "weight": 60.0, "value": 180.0},
        {"name": "Battery B", "weight": 50.0, "value": 140.0},
        {"name": "Solar Feed", "weight": 30.0, "value": 60.0},
        {"name": "Wind Feed", "weight": 40.0, "value": 40.0},
    ]

with st.form("resource_form"):
    edited_resources = st.data_editor(
        pd.DataFrame(st.session_state.fractional_resources),
        num_rows="dynamic",
        use_container_width=True,
        key="fractional_editor"
    )

    capacity = st.number_input(
        "Terminal Capacity",
        min_value=0.0,
        value=100.0,
        step=10.0
    )

    strategy = st.selectbox(
        "Greedy Strategy",
        ["ratio", "value", "weight"],
        format_func=lambda x: {
            "ratio": "Highest Value / Weight Ratio",
            "value": "Highest Total Value",
            "weight": "Lowest Weight"
        }[x]
    )

    submitted = st.form_submit_button(
        "RUN OPTIMIZATION",
        use_container_width=True
    )

# -------------------------------
# RUN ALGORITHM
# -------------------------------

if submitted:
    try:
        resources = edited_resources.to_dict("records")

        if not resources:
            st.error("Please add at least one resource.")
        else:
            result = fractional_knapsack(
                resources,
                capacity,
                strategy
            )

            st.session_state.fractional_result = result
            st.session_state.fractional_strategy = strategy
            st.session_state.fractional_resources = resources

    except Exception as error:
        st.error(f"Input Error: {error}")

# -------------------------------
# RESULTS SECTION
# -------------------------------

if "fractional_result" in st.session_state:

    result = st.session_state.fractional_result

    st.markdown("---")
    st.subheader("Optimization Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Value",
        f"{result['total_value']:.2f}"
    )

    col2.metric(
        "Used Capacity",
        f"{result['used_capacity']:.2f}"
    )

    col3.metric(
        "Remaining Capacity",
        f"{result['remaining_capacity']:.2f}"
    )

    st.markdown("### Selected Resources")

    selected_df = pd.DataFrame(
        result["selected_resources"]
    )

    if not selected_df.empty:
        selected_df["fraction"] = (
            selected_df["fraction"] * 100
        ).round(2)

        selected_df = selected_df.rename(columns={
            "name": "Resource",
            "taken_weight": "Allocated Weight",
            "fraction": "Usage %",
            "gained_value": "Gained Value"
        })

        st.dataframe(
            selected_df,
            use_container_width=True,
            hide_index=True
        )

        chart = px.bar(
            selected_df,
            x="Resource",
            y="Gained Value",
            color="Resource",
            title="Value Contribution by Resource",
            template="plotly_dark"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )
    else:
        st.info("No resources were selected.")

    st.markdown("### Strategy Comparison")

    comparison = []

    for current_strategy in ["ratio", "value", "weight"]:
        try:
            current_result = fractional_knapsack(
                st.session_state.fractional_resources,
                capacity,
                current_strategy
            )

            comparison.append({
                "Strategy": current_strategy.title(),
                "Total Value": current_result["total_value"],
                "Used Capacity": current_result["used_capacity"]
            })

        except Exception as error:
            st.warning(str(error))

    comparison_df = pd.DataFrame(comparison)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    comparison_chart = px.bar(
        comparison_df,
        x="Strategy",
        y="Total Value",
        color="Strategy",
        title="Greedy Strategy Performance",
        template="plotly_dark"
    )

    st.plotly_chart(
        comparison_chart,
        use_container_width=True
    )

    st.download_button(
        "Download Results CSV",
        data=comparison_df.to_csv(index=False),
        file_name="fractional_knapsack_results.csv",
        mime="text/csv"
    )
