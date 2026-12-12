import os
import sys
import streamlit as st
import pandas as pd

# ضمان ربط مسار المشروع
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# استدعاء الخوارزميات الحقيقية من المجلد
from Case_2.fractional_knapsack import fractional_knapsack
from Case_2.hybrid_dispatch import hybrid_naive, hybrid_optimized, hybrid_heuristic
from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
)
from Case_2.load_balancing import (
    sequential_greedy,
    exhaustive_load_balancing,
    fractional_upper_bound
)

def show_page():
    st.title("⚖️ Case 2: Bulk Cargo & Vessel Stowage Allocation")
    st.caption("PortNexus Automated Terminal | Knapsack & Optimization Analysis")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Task 2.1: Fractional Bulk Cargo",
        "Task 2.2: Hybrid Loading",
        "Task 2.3: 0/1 Knapsack Stress-Test",
        "Task 2.4: Dual-Feeder Load Balancing",
    ])

    # ------------------ TASK 2.1 ------------------
    with tab1:
        st.subheader("Task 2.1: Bulk Commodity Loading (Fractional Knapsack)")
        capacity = st.number_input("Bulk Carrier Capacity W (tons)", min_value=1.0, value=100.0, step=10.0, key="cap_21")
        strategy = st.selectbox("Greedy Strategy", ["ratio", "value", "weight"], key="strat_21")

        resources = [
            {"name": "Turbine Crate", "weight": 60.0, "value": 180.0},
            {"name": "Reefer Unit A", "weight": 50.0, "value": 140.0},
            {"name": "Reefer Unit B", "weight": 50.0, "value": 140.0},
            {"name": "Bulk Copper", "weight": 30.0, "value": 60.0},
            {"name": "Bulk Timber", "weight": 40.0, "value": 40.0},
        ]

        if st.button("▶️ Run Optimization", key="btn_21"):
            res = fractional_knapsack(resources, capacity, strategy)
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Value", f"{res['total_value']:.2f}")
            col2.metric("Used Capacity", f"{res['used_capacity']:.2f}")
            col3.metric("Remaining Capacity", f"{res['remaining_capacity']:.2f}")
            st.dataframe(pd.DataFrame(res["selected_resources"]), use_container_width=True)

    # ------------------ TASK 2.2 ------------------
    with tab2:
        st.subheader("Task 2.2: Hybrid Loading (Naive vs. Optimized)")
        k_val = st.slider("Indivisible Items (k)", 1, 15, 3, key="k_22")
        m_val = st.select_slider("Divisible Commodities (m)", options=[10, 100, 1000], value=100, key="m_22")

        if st.button("▶️ Compare Hybrid Solvers", key="btn_22"):
            indivisible = [{"name": f"Item_{i}", "weight": 10 + i * 5, "value": 50 + i * 20} for i in range(k_val)]
            divisible = [{"name": f"Bulk_{j}", "weight": 5 + j, "value": 10 + j * 2} for j in range(m_val)]
            
            opt_res = hybrid_optimized(indivisible, divisible, capacity=100)
            heur_res = hybrid_heuristic(indivisible, divisible, capacity=100)

            df_res = pd.DataFrame([
                {"Algorithm": "Optimized Hybrid (Prefix + Binary)", "Total Value": opt_res["total_value"], "Subsets Checked": opt_res["subsets_checked"]},
                {"Algorithm": "Heuristic Strategy", "Total Value": heur_res["total_value"], "Subsets Checked": heur_res["subsets_checked"]}
            ])
            st.dataframe(df_res, use_container_width=True)

    # ------------------ TASK 2.3 ------------------
    with tab3:
        st.subheader("Task 2.3: 0/1 Knapsack Stress-Test")
        cap_01 = st.number_input("Knapsack Capacity", min_value=1, value=50, key="cap_23")
        items_01 = [
            {"name": "Item A", "weight": 10, "value": 60},
            {"name": "Item B", "weight": 20, "value": 100},
            {"name": "Item C", "weight": 30, "value": 120}
        ]

        if st.button("▶️ Run 0/1 Knapsack Comparison", key="btn_23"):
            g_res = greedy_zero_one_knapsack(items_01, cap_01)
            ex_res = exhaustive_zero_one_knapsack(items_01, cap_01)
            dp_res = dynamic_programming_knapsack(items_01, cap_01)
            bnb_res = branch_and_bound_knapsack(items_01, cap_01)

            df_01 = pd.DataFrame([
                {"Algorithm": "Ratio Greedy", "Total Value": g_res["total_value"]},
                {"Algorithm": "Exhaustive (2^n)", "Total Value": ex_res["total_value"]},
                {"Algorithm": "Dynamic Programming O(nW)", "Total Value": dp_res["total_value"]},
                {"Algorithm": "Branch & Bound", "Total Value": bnb_res["total_value"]}
            ])
            st.dataframe(df_01, use_container_width=True)

    # ------------------ TASK 2.4 ------------------
    with tab4:
        st.subheader("Task 2.4: Dual-Feeder Load Balancing")
        c1 = st.number_input("Barge 1 Capacity", value=40, key="c1_24")
        c2 = st.number_input("Barge 2 Capacity", value=40, key="c2_24")
        barge_items = [
            {"name": "Load A", "weight": 10, "value": 60},
            {"name": "Load B", "weight": 20, "value": 100},
            {"name": "Load C", "weight": 30, "value": 120},
            {"name": "Load D", "weight": 15, "value": 75}
        ]

        if st.button("▶️ Run Load Balancing", key="btn_24"):
            seq = sequential_greedy(barge_items, c1, c2)
            ex = exhaustive_load_balancing(barge_items, c1, c2)
            ub = fractional_upper_bound(barge_items, c1, c2)

            df_lb = pd.DataFrame([
                {"Method": "Sequential Greedy", "Total Value": seq["total_value"]},
                {"Method": "Exhaustive (3^n)", "Total Value": ex["total_value"]},
                {"Method": "Fractional Upper Bound", "Total Value": ub}
            ])
            st.dataframe(df_lb, use_container_width=True)

if __name__ == "__main__":
    show_page()