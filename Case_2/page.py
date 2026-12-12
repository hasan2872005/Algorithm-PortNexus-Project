import os
import sys
import streamlit as st
import pandas as pd

# إضافة المسار الرئيسي للمشروع
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# استدعاء الخوارزميات الحقيقية من مجلد Case_2
from Case_2.fractional_knapsack import fractional_knapsack
from Case_2.hybrid_dispatch import (
    hybrid_naive,
    hybrid_optimized,
    hybrid_heuristic,
)
from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack,
    branch_and_bound_knapsack,
)
from Case_2.load_balancing import (
    sequential_greedy,
    exhaustive_load_balancing,
    fractional_upper_bound,
)


def show_page():
    st.title("⚖️ Case 2: Vessel Stowage & Bulk Cargo Allocation")
    st.caption("PortNexus Automated Terminal | Optimization & Knapsack Analysis")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Task 2.1: Fractional Bulk Cargo",
        "Task 2.2: Hybrid Container Loading",
        "Task 2.3: 0/1 Knapsack Stress-Test",
        "Task 2.4: Dual-Feeder Load Balancing",
    ])

    # ---------------- Task 2.1 ----------------
    with tab1:
        st.subheader("Task 2.1: Fractional Knapsack Optimization")
        capacity = st.number_input("Hold Capacity W", min_value=1.0, value=100.0, step=10.0)
        strategy = st.selectbox(
            "Greedy Strategy",
            ["ratio", "value", "weight"],
            format_func=lambda x: {
                "ratio": "Highest Value/Weight Ratio",
                "value": "Highest Total Value",
                "weight": "Lowest Weight",
            }[x],
        )

        sample_resources = [
            {"name": "Diesel Turbine A", "weight": 60.0, "value": 180.0},
            {"name": "Battery Bank B", "weight": 50.0, "value": 140.0},
            {"name": "Solar Feed", "weight": 30.0, "value": 60.0},
            {"name": "Wind Feed", "weight": 40.0, "value": 40.0},
        ]

        if st.button("Run Fractional Optimization", key="btn_21"):
            res = fractional_knapsack(sample_resources, capacity, strategy=strategy)
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Value", f"{res['total_value']:.2f}")
            c2.metric("Used Capacity", f"{res['used_capacity']:.2f}")
            c3.metric("Remaining Capacity", f"{res['remaining_capacity']:.2f}")
            st.dataframe(pd.DataFrame(res["selected_resources"]), use_container_width=True)

    # ---------------- Task 2.2 ----------------
    with tab2:
        st.subheader("Task 2.2: Hybrid Vessel Loading (Divisible & Indivisible)")
        
        indivisible = [
            {"name": "Turbine A", "weight": 60, "value": 180},
            {"name": "Battery B", "weight": 50, "value": 140},
            {"name": "Battery C", "weight": 50, "value": 140},
        ]
        divisible = [
            {"name": "Solar Feed", "weight": 30, "value": 60},
            {"name": "Wind Feed", "weight": 40, "value": 40},
        ]

        if st.button("Compare Hybrid Solvers", key="btn_22"):
            naive_res = hybrid_naive(indivisible, divisible, 100)
            opt_res = hybrid_optimized(indivisible, divisible, 100)
            heur_res = hybrid_heuristic(indivisible, divisible, 100)

            df_comp = pd.DataFrame([
                {"Algorithm": "Naive O(2^k * m)", "Total Value": naive_res["total_value"], "Subsets": naive_res["subsets_checked"]},
                {"Algorithm": "Optimized O(2^k log m)", "Total Value": opt_res["total_value"], "Subsets": opt_res["subsets_checked"]},
                {"Algorithm": "Heuristic (Fast)", "Total Value": heur_res["total_value"], "Subsets": heur_res["subsets_checked"]},
            ])
            st.dataframe(df_comp, use_container_width=True)

    # ---------------- Task 2.3 ----------------
    with tab3:
        st.subheader("Task 2.3: 0/1 Knapsack Stress-Test")
        items_01 = [
            {"name": "Item A", "weight": 10, "value": 60},
            {"name": "Item B", "weight": 20, "value": 100},
            {"name": "Item C", "weight": 30, "value": 120},
        ]
        cap_01 = st.number_input("Knapsack Capacity", min_value=1, value=50)

        if st.button("Evaluate 0/1 Algorithms", key="btn_23"):
            g_res = greedy_zero_one_knapsack(items_01, cap_01)
            ex_res = exhaustive_zero_one_knapsack(items_01, cap_01)
            dp_res = dynamic_programming_knapsack(items_01, cap_01)
            bnb_res = branch_and_bound_knapsack(items_01, cap_01)

            df_01 = pd.DataFrame([
                {"Algorithm": "Greedy Ratio", "Total Value": g_res["total_value"]},
                {"Algorithm": "Exhaustive (2^n)", "Total Value": ex_res["total_value"]},
                {"Algorithm": "Dynamic Programming O(nW)", "Total Value": dp_res["total_value"]},
                {"Algorithm": "Branch & Bound", "Total Value": bnb_res["total_value"]},
            ])
            st.dataframe(df_01, use_container_width=True)

    # ---------------- Task 2.4 ----------------
    with tab4:
        st.subheader("Task 2.4: Dual-Feeder Load Balancing")
        c1_val = st.number_input("Barge 1 Capacity", value=40)
        c2_val = st.number_input("Barge 2 Capacity", value=40)

        barge_items = [
            {"name": "Load A", "weight": 10, "value": 60},
            {"name": "Load B", "weight": 20, "value": 100},
            {"name": "Load C", "weight": 30, "value": 120},
            {"name": "Load D", "weight": 15, "value": 75},
        ]

        if st.button("Run Load Balancing Comparison", key="btn_24"):
            seq_res = sequential_greedy(barge_items, c1_val, c2_val)
            ex_res = exhaustive_load_balancing(barge_items, c1_val, c2_val)
            ub_val = fractional_upper_bound(barge_items, c1_val, c2_val)

            df_lb = pd.DataFrame([
                {"Strategy": "Sequential Greedy", "Total Value": seq_res["total_value"]},
                {"Strategy": "Exhaustive (3^n)", "Total Value": ex_res["total_value"]},
                {"Strategy": "Fractional Upper Bound", "Total Value": ub_val},
            ])
            st.dataframe(df_lb, use_container_width=True)


if __name__ == "__main__":
    show_page()