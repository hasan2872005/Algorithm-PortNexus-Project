import os
import sys
import time
import math
import random
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# لضمان رؤية مجلد المشروع الرئيسي عند التشغيل المباشر أو من app.py
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from Case_1.sorting import (
    insertion_sort,
    selection_sort,
    merge_sort,
    quick_sort_median3,
    adaptive_hybrid_sort,
)
from Case_1.duplicate_detection import (
    detect_duplicates_brute_force,
    detect_duplicates_sort_then_scan,
    run_crossover_experiment,
)
from Case_1.searching import (
    linear_search,
    iterative_binary_search,
    recursive_binary_search,
    run_breakeven_experiment,
)
from Case_1.merging import (
    merge_strategy_a,
    merge_strategy_b,
    merge_strategy_c,
)


def show_page():
    st.title("🚢 Case 1: Customs Manifest & Vessel Tracking Pipeline")
    st.caption("PortNexus Automated Container Terminal | Sorting, Searching & Merging Analysis")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Task 1.1: Berth Priority Sorting",
        "Task 1.2: Duplicate Detection (N0)",
        "Task 1.3: Cargo Registry Search (q)",
        "Task 1.4: Gate Check-Ins Merging",
    ])

    # ==================== TASK 1.1 ====================
    with tab1:
        st.subheader("Task 1.1: Prioritize Berth Scheduling (Descending Ratio)")
        col1, col2 = st.columns(2)
        with col1:
            n_vessels = st.slider("Number of Vessels (N)", min_value=10, max_value=1000, value=100, step=10)
        with col2:
            nearly_sorted_mode = st.checkbox("Simulate Nearly-Sorted Arrival Schedule (k swaps)")

        if st.button("Run Sorting Comparison", key="btn_11"):
            vessels = [
                {
                    "id": f"VSL-{i:04d}",
                    "ratio": round(random.uniform(1.0, 500.0), 2)
                }
                for i in range(n_vessels)
            ]
            if nearly_sorted_mode:
                vessels.sort(key=lambda x: x["ratio"], reverse=True)
                for _ in range(max(1, n_vessels // 20)):
                    idx = random.randint(0, n_vessels - 2)
                    vessels[idx], vessels[idx + 1] = vessels[idx + 1], vessels[idx]

            algorithms = [
                ("Insertion Sort", insertion_sort, "O(N) / O(N²)"),
                ("Selection Sort", selection_sort, "Θ(N²)"),
                ("Merge Sort", merge_sort, "Θ(N log N)"),
                ("Quick Sort (Median-of-3)", quick_sort_median3, "O(N log N) avg"),
                ("Adaptive Hybrid Sort", adaptive_hybrid_sort, "O(N) best / O(N log N)"),
            ]

            rows = []
            for name, func, complexity in algorithms:
                t0 = time.perf_counter()
                _, comps = func(vessels, key_func=lambda x: x["ratio"])
                elapsed_ms = (time.perf_counter() - t0) * 1000
                rows.append({
                    "Algorithm": name,
                    "Asymptotic Complexity": complexity,
                    "Actual Comparisons": comps,
                    "Execution Time (ms)": round(elapsed_ms, 4),
                })

            df_sort = pd.DataFrame(rows)
            st.dataframe(df_sort, use_container_width=True)
            st.bar_chart(df_sort.set_index("Algorithm")["Actual Comparisons"])

    # ==================== TASK 1.2 ====================
    with tab2:
        st.subheader("Task 1.2: Detect Duplicate Bill-of-Lading Records")
        st.latex(r"C_{\text{worst}}(N) = \sum_{i=0}^{N-2}(N - 1 - i) = \frac{N(N-1)}{2} = \Theta(N^2)")

        if st.button("Run Crossover Threshold (N0) Experiment", key="btn_12"):
            with st.spinner("Running benchmark across batch sizes..."):
                res = run_crossover_experiment(save_plot_path=None)

            c1, c2 = st.columns(2)
            c1.metric("Crossover N0 (Comparisons)", f"N = {res['crossover_n0_comparisons']}")
            c2.metric("Crossover N0 (Runtime)", f"N = {res['crossover_n0_time']}")

            df_dup = pd.DataFrame({
                "Batch Size (N)": res["sizes"],
                "Brute Force Comparisons": res["bf_comparisons"],
                "Sort-then-Scan Comparisons": res["ss_comparisons"],
                "Brute Force Time (ms)": res["bf_times_ms"],
                "Sort-then-Scan Time (ms)": res["ss_times_ms"],
            })
            st.dataframe(df_dup, use_container_width=True)

            fig, ax = plt.subplots(figsize=(7, 4))
            ax.plot(res["sizes"], res["bf_times_ms"], marker="o", label="Brute Force O(N²)")
            ax.plot(res["sizes"], res["ss_times_ms"], marker="s", label="Sort-then-Scan O(N log N)")
            if res["crossover_n0_time"]:
                ax.axvline(res["crossover_n0_time"], color="red", linestyle="--", label=f"N0 ≈ {res['crossover_n0_time']}")
            ax.set_xlabel("Batch Size (N)")
            ax.set_ylabel("Time (ms)")
            ax.set_title("Empirical Crossover Threshold N0")
            ax.legend()
            ax.grid(True, alpha=0.3)
            st.pyplot(fig)

    # ==================== TASK 1.3 ====================
    with tab3:
        st.subheader("Task 1.3: Query Hazardous Cargo Registry")
        col1, col2 = st.columns(2)
        with col1:
            n_db = st.number_input("Registry Size (N)", min_value=100, max_value=100_000, value=1000, step=100)
        with col2:
            target_id = st.number_input("Target Container ID (-1 for Not Found)", min_value=-10, max_value=100_000, value=-1)

        if st.button("Compare Search Algorithms", key="btn_13_single"):
            db = list(range(int(n_db)))
            idx_l, comp_l = linear_search(db, int(target_id))
            idx_i, comp_i = iterative_binary_search(db, int(target_id))
            idx_r, comp_r, calls_r = recursive_binary_search(db, int(target_id))

            df_search = pd.DataFrame([
                {"Method": "Linear Search", "Found Index": idx_l, "Key Comparisons": comp_l, "Stack Calls": "N/A (Iterative)"},
                {"Method": "Iterative Binary Search", "Found Index": idx_i, "Key Comparisons": comp_i, "Stack Calls": "0 (O(1) Space)"},
                {"Method": "Recursive Binary Search", "Found Index": idx_r, "Key Comparisons": comp_r, "Stack Calls": f"{calls_r} (Includes Base Case)"},
            ])
            st.dataframe(df_search, use_container_width=True)

        st.divider()
        if st.button("Run Break-Even Queries (q) Experiment", key="btn_13_q"):
            with st.spinner("Benchmarking q queries..."):
                res_q = run_breakeven_experiment(n=20_000, save_plot_path=None)

            c1, c2 = st.columns(2)
            c1.metric("Theoretical Break-Even q (N=10^6, Worst-Case)", f"q = {res_q['q_theoretical_worst_case']} queries")
            c2.metric("Empirical Break-Even q (N=20,000)", f"q ≈ {res_q['empirical_breakeven_q']} queries")

            fig2, ax2 = plt.subplots(figsize=(7, 4))
            ax2.plot(res_q["q_values"], res_q["linear_times_ms"], marker="o", label="q Unsorted Linear Searches")
            ax2.plot(res_q["q_values"], res_q["sort_binary_times_ms"], marker="s", label="Sort Once + q Binary Searches")
            if res_q["empirical_breakeven_q"]:
                ax2.axvline(res_q["empirical_breakeven_q"], color="green", linestyle="--", label=f"Break-even q ≈ {res_q['empirical_breakeven_q']}")
            ax2.set_xlabel("Number of Queries (q)")
            ax2.set_ylabel("Total Time (ms)")
            ax2.set_title("Break-Even Analysis: Unsorted Linear vs Sort + Binary Search")
            ax2.legend()
            ax2.grid(True, alpha=0.3)
            st.pyplot(fig2)

    # ==================== TASK 1.4 ====================
    with tab4:
        st.subheader("Task 1.4: Merge Hourly Gate Check-Ins into Master Ledger")
        n_master = st.slider("Master Ledger Size (n)", min_value=100, max_value=10_000, value=2000, step=100)

        if st.button("Compare Merging Strategies Across Regimes", key="btn_14"):
            master = sorted(random.sample(range(n_master * 10), n_master))
            regimes = [
                ("m = 5 (Small Batch)", 5),
                (f"m = √n ({int(math.sqrt(n_master))})", int(math.sqrt(n_master))),
                (f"m = n ({n_master})", n_master),
            ]

            merge_rows = []
            for label, m_val in regimes:
                batch = sorted(random.sample(range(n_master * 10), m_val))

                t0 = time.perf_counter()
                _, ca, _ = merge_strategy_a(master, batch)
                ta = (time.perf_counter() - t0) * 1000

                t0 = time.perf_counter()
                _, cb, _ = merge_strategy_b(master, batch)
                tb = (time.perf_counter() - t0) * 1000

                t0 = time.perf_counter()
                _, cc, shifts = merge_strategy_c(master, batch)
                tc = (time.perf_counter() - t0) * 1000

                merge_rows.append({
                    "Regime": label,
                    "Strategy A (Re-sort) Comps": ca,
                    "Strategy B (Two-Pointer) Comps": cb,
                    "Strategy C (Binary+Shift) Comps": cc,
                    "Strategy C Shifts": shifts,
                    "Best Strategy": "Strategy C (In-place)" if m_val == 5 else "Strategy B (Linear Merge)",
                })

            st.dataframe(pd.DataFrame(merge_rows), use_container_width=True)


if __name__ == "__main__":
    show_page()