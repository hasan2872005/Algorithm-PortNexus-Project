"""
Case 4 - Streamlit Page: Terminal Operating System (TOS) Code Audit
Exposes show_page() for integration into the main PortNexus app.py.
"""

import pandas as pd
import streamlit as st

from Case_4.complexity_analysis import (
    COMPLEXITY_SUMMARY,
    run_empirical_counts,
)
from Case_4.defect_audit import (
    DEFECT_REPORT,
    f5_buggy_simulation,
    f5_fixed,
    f7_buggy_simulation,
    f7_fixed,
    f8_buggy_simulation,
    f8_fixed,
)
from Case_4.optimization import (
    OPTIMIZATION_SUMMARY,
    run_benchmarks,
)


def show_page():
    st.title("Case 4: Terminal Operating System (TOS) Code Audit")
    st.markdown(
        "Asymptotic analysis, defect auditing, and algorithmic optimization "
        "for TOS code fragments **F1–F9**."
    )

    tab1, tab2, tab3 = st.tabs([
        "Task 4.1: Complexity Analysis",
        "Task 4.2: Defect Audit",
        "Task 4.3: Optimization & Benchmarks",
    ])

    # ---------------------------------------------------------
    # Tab 1: Task 4.1 - Complexity Analysis
    # ---------------------------------------------------------
    with tab1:
        st.subheader("Theoretical Complexity Summary (F1–F9)")
        st.dataframe(pd.DataFrame(COMPLEXITY_SUMMARY), use_container_width=True)

        st.subheader("Empirical Basic-Operation Counter")
        n_val = st.slider("Select input size (n) for empirical test:", min_value=1, max_value=16, value=8)
        counts = run_empirical_counts(n_val)
        counts_df = pd.DataFrame({
            "Fragment": list(counts.keys()),
            "Basic Operations": list(counts.values()),
        })

        col1, col2 = st.columns([1, 2])
        with col1:
            st.dataframe(counts_df, use_container_width=True)
        with col2:
            st.bar_chart(counts_df.set_index("Fragment"))

    # ---------------------------------------------------------
    # Tab 2: Task 4.2 - Defect & Infinite-Loop Audit
    # ---------------------------------------------------------
    with tab2:
        st.subheader("Identified Defects & Patched Complexities")
        st.dataframe(pd.DataFrame(DEFECT_REPORT), use_container_width=True)

        st.subheader("Live Defect Demonstration (Safe Simulation vs. Patched)")
        frag_choice = st.selectbox("Choose defective fragment to test:", ["F7", "F8", "F5"])

        if frag_choice == "F7":
            test_n = st.number_input("Input n (minimal failing = 1):", value=1, step=1)
            if st.button("Run F7 Audit"):
                st.error(f"Original F7({test_n}): {f7_buggy_simulation(int(test_n))}")
                st.success(f"Patched F7({test_n}): Terminated cleanly in {f7_fixed(int(test_n))} ops.")

        elif frag_choice == "F8":
            test_n = st.number_input("Input n (minimal failing = 0 or 2):", value=2, step=1)
            if st.button("Run F8 Audit"):
                st.error(f"Original F8({test_n}): {f8_buggy_simulation(int(test_n))}")
                val, calls = f8_fixed(int(test_n))
                st.success(f"Patched F8({test_n}): Value = {val}, Calls = {calls}.")

        elif frag_choice == "F5":
            test_n = st.number_input("Input n (minimal failing = -1):", value=-1, step=1)
            if st.button("Run F5 Audit"):
                st.error(f"Original F5({test_n}): {f5_buggy_simulation(int(test_n))}")
                val, calls = f5_fixed(int(test_n))
                st.success(f"Patched F5({test_n}): Value = {val}, Calls = {calls}.")

    # ---------------------------------------------------------
    # Tab 3: Task 4.3 - Optimization & Benchmarks
    # ---------------------------------------------------------
    with tab3:
        st.subheader("Optimization Strategy (Slowest Two Fragments)")
        st.dataframe(pd.DataFrame(OPTIMIZATION_SUMMARY), use_container_width=True)

        st.subheader("Benchmark Comparison (n = 10, 20, 30, 40)")
        if st.button("Run Benchmarks"):
            with st.spinner("Running benchmarks..."):
                bench_rows = run_benchmarks((10, 20, 30, 40))
            bench_df = pd.DataFrame(bench_rows)
            st.dataframe(bench_df, use_container_width=True)

            st.markdown("#### Execution Time Comparison (ms)")
            chart_df = bench_df.set_index("n")[["F5 Old (ms)", "F5 New (ms)", "F8 Old (ms)", "F8 New (ms)"]]
            st.line_chart(chart_df)


if __name__ == "__main__":
    show_page()