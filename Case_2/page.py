import os
import sys
import streamlit as st
import pandas as pd

# لضمان رؤية المجلد الرئيسي للمشروع
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# استدعاء ملفات Case 2 الخاصة بزميلك
try:
    from Case_2.fractional_knapsack import fractional_knapsack
except ImportError:
    fractional_knapsack = None

try:
    from Case_2.hybrid_dispatch import hybrid_dispatch_naive, hybrid_dispatch_optimized
except ImportError:
    hybrid_dispatch_naive = hybrid_dispatch_optimized = None

try:
    from Case_2.zero_one_knapsack import solve_01_knapsack_dp, solve_01_knapsack_greedy
except ImportError:
    solve_01_knapsack_dp = solve_01_knapsack_greedy = None

try:
    from Case_2.load_balancing import dual_barge_packing
except ImportError:
    dual_barge_packing = None


def show_page():
    st.title("⚖️ Case 2: Bulk Cargo & Vessel Stowage Allocation")
    st.caption("PortNexus Automated Container Terminal | Knapsack & Optimization Analysis")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Task 2.1: Fractional Bulk Cargo",
        "Task 2.2: Hybrid Container & Bulk Loading",
        "Task 2.3: 0/1 Knapsack Stress-Test",
        "Task 2.4: Dual-Feeder Barge Dispatch",
    ])

    # ------------------ TASK 2.1 ------------------
    with tab1:
        st.subheader("Task 2.1: Bulk Commodity Loading (Fractional Knapsack)")
        st.markdown("Optimization based on **Value-to-Weight Ratio** ($v_i / w_i$).")
        capacity = st.number_input("Bulk Carrier Capacity W (tons)", min_value=10, max_value=1000, value=100)

        # مثال التتبع اليدوي المذكور في المشروع
        items_data = [
            {"Item": "Turbine Crate (Indivisible)", "Weight": 60, "Value": 180, "Type": "Indivisible"},
            {"Item": "Reefer Unit A (Indivisible)", "Weight": 50, "Value": 140, "Type": "Indivisible"},
            {"Item": "Reefer Unit B (Indivisible)", "Weight": 50, "Value": 140, "Type": "Indivisible"},
            {"Item": "Bulk Copper (Divisible)", "Weight": 30, "Value": 60, "Type": "Divisible"},
            {"Item": "Bulk Timber (Divisible)", "Weight": 40, "Value": 40, "Type": "Divisible"},
        ]

        df_items = pd.DataFrame(items_data)
        df_items["Ratio (v/w)"] = df_items["Value"] / df_items["Weight"]
        st.dataframe(df_items, use_container_width=True)

    # ------------------ TASK 2.2 ------------------
    with tab2:
        st.subheader("Task 2.2: Hybrid Loading (Naive vs. Optimized)")
        st.markdown("""
        - **Version 1 (Naive):** Scans all $m$ divisible lots for every subset ($O(2^k \cdot m)$).
        - **Version 2 (Optimized):** Precomputes prefix arrays and uses **Binary Search** ($O(2^k \log m)$).
        """)
        col1, col2 = st.columns(2)
        k_val = col1.slider("Indivisible Items (k)", 5, 30, 15)
        m_val = col2.select_slider("Divisible Commodities (m)", options=[100, 1000, 10000, 100000])

        if k_val >= 35:
            st.warning("⚠️ Computational Intractability: $2^{35} \\approx 34.3$ billion iterations! Fallback to ratio-greedy heuristic recommended.")

    # ------------------ TASK 2.3 ------------------
    with tab3:
        st.subheader("Task 2.3: Stress-Testing Greedy on 0/1 Knapsack")
        st.markdown("Comparing Ratio-Greedy against Exhaustive Search ($2^{12}$) across random instances.")
        st.info("Dynamic Programming $O(nW)$ is preferred over exhaustive search when $W$ is bounded.")

    # ------------------ TASK 2.4 ------------------
    with tab4:
        st.subheader("Task 2.4: Dual-Feeder Barge Dispatch ($W_1$ & $W_2$)")
        st.markdown("Comparing Sequential Ratio-Greedy vs. Exhaustive $3^n$ Assignment vs. Combined Upper Bound ($W_1 + W_2$).")


if __name__ == "__main__":
    show_page()