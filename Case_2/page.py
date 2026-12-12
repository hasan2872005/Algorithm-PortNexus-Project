import time
import math
import pandas as pd
import plotly.express as px
import streamlit as st

from Case_2.fractional_knapsack import fractional_knapsack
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
from Case_2.hybrid_dispatch import (
    hybrid_naive,
    hybrid_optimized,
    hybrid_heuristic,
)

st.set_page_config(
    page_title="PortNexus | Resource Optimization",
    page_icon="⚡",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { --bg:#07111F; --panel:#101E30; --line:#233A50; --text:#EAF2F8; --muted:#91A5B8; --teal:#42D9D0; }
html, body, [class*="css"] { font-family:'Inter',sans-serif; }
.stApp {
 background: radial-gradient(circle at 82% 0%,rgba(66,217,208,.08),transparent 28%),
 linear-gradient(145deg,#07111F 0%,#091827 55%,#0A1726 100%);
 color:var(--text);
}
.block-container { max-width:1460px; padding-top:1.8rem; padding-bottom:3rem; }
[data-testid="stHeader"] { background:transparent; }
[data-testid="stSidebar"] { background:#091624; border-right:1px solid #1D3146; }
[data-testid="stSidebar"] > div { padding-top:1.4rem; }
h1,h2,h3 { color:var(--text)!important; letter-spacing:-.035em; }
h1 { font-size:2.15rem!important; font-weight:800!important; }
h2 { font-size:1.45rem!important; font-weight:700!important; }
h3 { font-size:1.08rem!important; font-weight:700!important; }
p,label,.stCaption { color:var(--muted); }
hr { border-color:var(--line); }
[data-testid="stMetric"] {
 background:linear-gradient(145deg,#14263A,#101F31); border:1px solid #294158;
 border-radius:15px; padding:17px 19px; box-shadow:0 8px 24px rgba(0,0,0,.12);
}
[data-testid="stMetricLabel"] { color:#A8BDCE!important; font-size:.82rem; }
[data-testid="stMetricValue"] { color:#F4FAFD!important; font-weight:750; }
.stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"]>button {
 background:linear-gradient(100deg,#42D9D0,#32BFC4); color:#061521; border:0;
 border-radius:10px; min-height:2.8rem; font-weight:750; transition:.18s ease;
}
.stButton>button:hover,.stDownloadButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover {
 background:#71E9E1; color:#061521; border:0; transform:translateY(-1px);
}
div[data-testid="stDataFrame"],div[data-testid="stTable"] { border:1px solid #294158; border-radius:12px; overflow:hidden; }
[data-testid="stSelectbox"]>div,[data-testid="stNumberInput"]>div,[data-testid="stMultiSelect"]>div {
 background:#101F31; border-radius:10px;
}
[data-testid="stAlert"] { border-radius:12px; }
[data-testid="stRadio"]>div { gap:.35rem; }
[data-testid="stRadio"] label { background:#102034; border:1px solid #1E354B; border-radius:10px; padding:9px 12px; margin:2px 0; }
[data-testid="stRadio"] label:hover { border-color:var(--teal); }
[data-testid="stPlotlyChart"] { background:#0D1B2B; border:1px solid #20374D; border-radius:14px; padding:8px; }
.pn-brand { display:flex; align-items:center; gap:11px; padding:9px 4px 22px; }
.pn-mark { width:40px; height:40px; border-radius:12px; display:flex; align-items:center; justify-content:center; color:#061521; font-size:21px; font-weight:900; background:linear-gradient(135deg,#42D9D0,#A78BFA); }
.pn-brand-name { color:#F2F8FC; font-weight:800; font-size:18px; line-height:1.1; }
.pn-brand-sub { color:#8198AD; font-size:10px; letter-spacing:1.5px; margin-top:4px; }
.pn-topline { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #20364B; padding:0 0 14px; margin-bottom:22px; }
.pn-eyebrow { color:#42D9D0; font-size:11px; font-weight:800; letter-spacing:1.7px; }
.pn-status { color:#A7C1D1; font-size:11px; border:1px solid #294158; border-radius:30px; padding:6px 11px; background:#102034; }
.pn-status span { color:#42D9D0; }
.pn-note { color:#91A5B8; background:#102034; border:1px solid #203A51; border-radius:12px; padding:12px 14px; font-size:12px; }
</style>
""", unsafe_allow_html=True)

DEFAULT_ITEMS = [
    {"name": "Diesel A", "weight": 60, "value": 180},
    {"name": "Battery B", "weight": 50, "value": 140},
    {"name": "Solar Feed", "weight": 30, "value": 60},
    {"name": "Wind Feed", "weight": 40, "value": 40},
]


def item_editor(key, defaults, label="Resources", integer_weights=False):
    st.subheader(label)

    edited = st.data_editor(
        pd.DataFrame(defaults),
        num_rows="dynamic",
        use_container_width=True,
        key=key,
        column_config={
            "weight": st.column_config.NumberColumn(
                "Weight",
                min_value=1 if integer_weights else 0.001,
                step=1 if integer_weights else 0.1,
                format="%d" if integer_weights else "%.2f",
            ),
            "value": st.column_config.NumberColumn(
                "Value",
                min_value=0.0,
                step=0.1,
                format="%.2f",
            ),
        },
    )

    rows = edited.to_dict("records")
    cleaned = []

    for i, row in enumerate(rows, start=1):
        name = str(row.get("name", "")).strip() or f"Item {i}"
        weight = float(row.get("weight", 0))
        value = float(row.get("value", 0))

        if not math.isfinite(weight) or not math.isfinite(value):
            raise ValueError("Weight and value must be finite numbers.")

        if weight <= 0:
            raise ValueError(f"{name}: weight must be greater than zero.")

        if value < 0:
            raise ValueError(f"{name}: value cannot be negative.")

        if integer_weights:
            # Round decimal weights to the nearest whole number automatically.
            weight = int(math.floor(weight + 0.5))
            if weight <= 0:
                raise ValueError(
                    f"{name}: Weight becomes zero after rounding. Please enter a larger weight."
                )

        cleaned.append({
            "name": name,
            "weight": weight,
            "value": value,
        })

    if not cleaned:
        raise ValueError("Please add at least one item.")

    return cleaned


def show_metrics(total_value, used=None, remaining=None):
    cols = st.columns(3 if used is not None else 1)
    cols[0].metric("Total Value", f"{total_value:,.2f}")
    if used is not None:
        cols[1].metric("Used Capacity", f"{used:,.2f}")
        cols[2].metric("Remaining Capacity", f"{remaining:,.2f}")


def show_table(rows, title="Selected Items", chart_key="selected_items"):
    st.subheader(title)
    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
        numeric = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        if numeric:
            chart_col = next(
                (c for c in ("gained_value", "value", "total_value") if c in numeric),
                None,
            )
            if chart_col:
                name_col = "name" if "name" in df.columns else df.columns[0]
                fig = px.bar(
                    df,
                    x=name_col,
                    y=chart_col,
                    template="plotly_dark",
                    title=f"{chart_col.replace('_', ' ').title()} by Item",
                )
                st.plotly_chart(
                    fig,
                    use_container_width=True,
                    key=f"{chart_key}_chart",
                )
    else:
        st.info("No items were selected.")


def timed_call(fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    return result, (time.perf_counter() - start) * 1000


st.sidebar.markdown("""
<div class="pn-brand">
  <div class="pn-mark">P</div>
  <div><div class="pn-brand-name">PortNexus</div><div class="pn-brand-sub">OPTIMIZATION SUITE</div></div>
</div>
""", unsafe_allow_html=True)
st.sidebar.markdown("##### WORKSPACE")
page_icons = {
    "Overview": "⌂  Overview",
    "Fractional Knapsack": "◈  Fractional Knapsack",
    "0/1 Knapsack": "▦  0/1 Knapsack",
    "Load Balancing": "⇄  Load Balancing",
    "Hybrid Dispatch": "⚡  Hybrid Dispatch",
}
page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Fractional Knapsack", "0/1 Knapsack", "Load Balancing", "Hybrid Dispatch"],
    format_func=lambda value: page_icons[value],
    label_visibility="collapsed",
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    '<div class="pn-note"><b style="color:#EAF2F8">Optimization workspace</b><br>'
    'Configure resources, compare strategies, and inspect allocation results.</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="pn-topline"><div class="pn-eyebrow">RESOURCE OPTIMIZATION PLATFORM</div>'
    '<div class="pn-status"><span>●</span> SYSTEM READY</div></div>',
    unsafe_allow_html=True,
)
st.title("PortNexus")
st.caption("A unified workspace for resource allocation, algorithm comparison, and performance analysis.")
st.markdown("---")

if page == "Overview":
    st.title("Project Overview")
    st.write("PortNexus compares resource-allocation strategies across four optimization problems.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Optimization Modules", "4")
    c2.metric("0/1 Algorithms", "4")
    c3.metric("Fractional Strategies", "3")
    c4.metric("Hybrid Strategies", "3")
    st.subheader("Available Modules")
    st.markdown("""
    - **Fractional Knapsack:** Ratio, value, and weight greedy strategies.
    - **0/1 Knapsack:** Greedy, Exhaustive Search, Dynamic Programming, and Branch & Bound.
    - **Load Balancing:** Sequential Greedy and Exhaustive assignment across two substations.
    - **Hybrid Dispatch:** Naive, Optimized, and Heuristic allocation of indivisible and divisible resources.
    """)
    st.info("Choose a module from the sidebar to configure inputs and run its algorithms.")

elif page == "Fractional Knapsack":
    st.title("Fractional Knapsack")
    st.caption("Greedy resource allocation where an item may be partially selected.")
    try:
        resources = item_editor("frac_editor", DEFAULT_ITEMS)
        capacity = st.number_input("Terminal Capacity", min_value=0.0, value=100.0, step=10.0, key="frac_capacity")
        strategy = st.selectbox(
            "Greedy Strategy",
            ["ratio", "value", "weight"],
            format_func=lambda x: {
                "ratio": "Highest Value / Weight Ratio",
                "value": "Highest Total Value",
                "weight": "Lowest Weight",
            }[x],
        )
        if st.button("RUN OPTIMIZATION", use_container_width=True):
            result, elapsed = timed_call(fractional_knapsack, resources, capacity, strategy)
            st.session_state["frac_result"] = result
            st.session_state["frac_elapsed"] = elapsed
            st.session_state["frac_resources"] = resources
            st.session_state["frac_capacity_saved"] = capacity
        if "frac_result" in st.session_state:
            result = st.session_state["frac_result"]
            st.markdown("---")
            a, b, c, d = st.columns(4)
            a.metric("Total Value", f"{result['total_value']:.2f}")
            b.metric("Used Capacity", f"{result['used_capacity']:.2f}")
            c.metric("Remaining", f"{result['remaining_capacity']:.2f}")
            d.metric("Execution Time", f"{st.session_state['frac_elapsed']:.3f} ms")
            selected = result["selected_resources"]
            if selected:
                df = pd.DataFrame(selected)
                df["Usage %"] = (df["fraction"] * 100).round(2)
                st.dataframe(df, use_container_width=True, hide_index=True)
                fig = px.bar(df, x="name", y="gained_value", color="name", template="plotly_dark",
                             title="Value Contribution by Resource")
                st.plotly_chart(fig, use_container_width=True, key="fractional_selected_resources_chart")
            else:
                st.info("No resources were selected.")
            comparison = []
            for current in ["ratio", "value", "weight"]:
                r, ms = timed_call(fractional_knapsack, st.session_state["frac_resources"],
                                   st.session_state["frac_capacity_saved"], current)
                comparison.append({"Strategy": current.title(), "Total Value": r["total_value"],
                                   "Used Capacity": r["used_capacity"], "Time (ms)": ms})
            comp = pd.DataFrame(comparison)
            st.subheader("Strategy Comparison")
            st.dataframe(comp, use_container_width=True, hide_index=True)
            fig = px.bar(comp, x="Strategy", y="Total Value", color="Strategy",
                         template="plotly_dark", title="Greedy Strategy Performance")
            st.plotly_chart(fig, use_container_width=True, key="fractional_strategy_comparison_chart")
            st.download_button("Download Comparison CSV", comp.to_csv(index=False),
                               "fractional_comparison.csv", "text/csv")
    except Exception as exc:
        st.error(f"Input or execution error: {exc}")

elif page == "0/1 Knapsack":
    st.title("0/1 Knapsack")
    st.caption("Each item is either selected completely or not selected.")

    try:
        items = item_editor(
            "zero_one_editor",
            DEFAULT_ITEMS,
            "Items",
            integer_weights=True
        )

        capacity = st.number_input(
            "Knapsack Capacity (integer)",
            min_value=0,
            value=100,
            step=1,
            key="zero_capacity"
        )

        st.info(
            "Decimal item weights are automatically rounded to the nearest whole number "
            "before running 0/1 Knapsack algorithms."
        )

        selected_algorithms = st.multiselect(
            "Algorithms to run",
            ["Greedy", "Exhaustive Search", "Dynamic Programming", "Branch & Bound"],
            default=["Greedy", "Dynamic Programming", "Branch & Bound"],
        )

        if "Exhaustive Search" in selected_algorithms and len(items) > 20:
            st.warning(
                "Exhaustive Search checks 2^n subsets and may take a long time. "
                "Reduce the item count before running it."
            )

        if st.button("RUN SELECTED ALGORITHMS", use_container_width=True):
            results = []
            details = {}

            funcs = {
                "Greedy": greedy_zero_one_knapsack,
                "Exhaustive Search": exhaustive_zero_one_knapsack,
                "Dynamic Programming": dynamic_programming_knapsack,
                "Branch & Bound": branch_and_bound_knapsack,
            }

            for name in selected_algorithms:
                if name == "Exhaustive Search" and len(items) > 20:
                    continue

                if name == "Dynamic Programming" and (
                    not float(capacity).is_integer()
                    or any(not float(item["weight"]).is_integer() for item in items)
                ):
                    st.warning(
                        "Skipped Dynamic Programming: integer weights and capacity are required."
                    )
                    continue

                try:
                    raw, ms = timed_call(funcs[name], items, capacity)

                    # 0/1 Knapsack algorithms return dictionaries, not tuples.
                    selected = raw["selected_items"]
                    total_weight = raw["total_weight"]
                    total_value = raw["total_value"]
                    details[name] = selected

                    extra = {}
                    if name == "Exhaustive Search":
                        extra["Subsets Checked"] = raw.get("subsets_checked", 0)
                    elif name == "Branch & Bound":
                        extra["Nodes Explored"] = raw.get("nodes_explored", 0)
                        extra["Branches Pruned"] = raw.get("branches_pruned", 0)

                    results.append({
                        "Algorithm": name,
                        "Total Value": total_value,
                        "Total Weight": total_weight,
                        "Time (ms)": ms,
                        **extra
                    })

                except Exception as exc:
                    st.error(f"{name}: {exc}")

            st.session_state["zero_results"] = results
            st.session_state["zero_details"] = details

        if st.session_state.get("zero_results"):
            df = pd.DataFrame(st.session_state["zero_results"])
            st.subheader("Algorithm Comparison")
            st.dataframe(df, use_container_width=True, hide_index=True)

            fig = px.bar(
                df,
                x="Algorithm",
                y="Total Value",
                color="Algorithm",
                template="plotly_dark",
                title="Total Value by Algorithm"
            )
            st.plotly_chart(
                fig,
                use_container_width=True,
                key="zero_one_algorithm_comparison_chart"
            )

            for name, selected in st.session_state["zero_details"].items():
                safe_name = name.lower().replace(" ", "_").replace("&", "and")
                show_table(
                    selected,
                    f"{name} — Selected Items",
                    f"zero_one_{safe_name}"
                )

            st.download_button(
                "Download Results CSV",
                df.to_csv(index=False),
                "zero_one_comparison.csv",
                "text/csv"
            )

    except Exception as exc:
        st.error(f"Input or execution error: {exc}")

elif page == "Load Balancing":
    st.title("Load Balancing")
    st.caption("Assign each indivisible load to Substation 1, Substation 2, or leave it offline.")
    try:
        items = item_editor("load_editor", DEFAULT_ITEMS, "Loads")
        c1, c2 = st.columns(2)
        capacity1 = c1.number_input("Substation 1 Capacity", min_value=0.0, value=100.0, step=10.0, key="load_capacity_1")
        capacity2 = c2.number_input("Substation 2 Capacity", min_value=0.0, value=100.0, step=10.0, key="load_capacity_2")
        if st.button("RUN LOAD BALANCING", use_container_width=True):
            greedy, greedy_ms = timed_call(sequential_greedy, items, capacity1, capacity2)
            exact = None
            exact_ms = None
            if len(items) <= 12:
                exact, exact_ms = timed_call(exhaustive_load_balancing, items, capacity1, capacity2)
            else:
                st.warning("Exhaustive Load Balancing checks 3^n assignments. It was skipped because there are more than 12 items.")
            upper = fractional_upper_bound(items, capacity1, capacity2)
            st.session_state["load_results"] = {
                "greedy": greedy, "greedy_ms": greedy_ms, "exact": exact,
                "exact_ms": exact_ms, "upper": upper,
            }
        if "load_results" in st.session_state:
            data = st.session_state["load_results"]
            st.markdown("---")
            st.subheader("Sequential Greedy")
            show_metrics(data["greedy"]["total_value"])
            g1, g2 = st.columns(2)
            g1.metric("Execution Time", f"{data['greedy_ms']:.3f} ms")
            g2.metric("Fractional Upper Bound", f"{data['upper']:.2f}")
            show_table(data["greedy"]["station1"], "Substation 1 — Greedy", "load_greedy_station1")
            show_table(data["greedy"]["station2"], "Substation 2 — Greedy", "load_greedy_station2")
            if data["exact"] is not None:
                st.subheader("Exhaustive Search")
                st.metric("Optimal Total Value", f"{data['exact']['total_value']:.2f}")
                st.caption(f"Assignments checked: {data['exact']['assignments_checked']:,} | Execution: {data['exact_ms']:.3f} ms")
                e1, e2 = st.columns(2)
                with e1:
                    show_table(data["exact"]["station1"], "Substation 1 — Exhaustive", "load_exact_station1")
                with e2:
                    show_table(data["exact"]["station2"], "Substation 2 — Exhaustive", "load_exact_station2")
                comp = pd.DataFrame([
                    {"Algorithm": "Sequential Greedy", "Total Value": data["greedy"]["total_value"], "Time (ms)": data["greedy_ms"]},
                    {"Algorithm": "Exhaustive Search", "Total Value": data["exact"]["total_value"], "Time (ms)": data["exact_ms"]},
                ])
                st.subheader("Comparison")
                st.dataframe(comp, use_container_width=True, hide_index=True)
                st.plotly_chart(
                    px.bar(comp, x="Algorithm", y="Total Value", color="Algorithm",
                           template="plotly_dark"),
                    use_container_width=True,
                    key="load_balancing_comparison_chart",
                )
                st.download_button("Download Results CSV", comp.to_csv(index=False),
                                   "load_balancing_comparison.csv", "text/csv")
    except Exception as exc:
        st.error(f"Input or execution error: {exc}")

elif page == "Hybrid Dispatch":
    st.title("Hybrid Dispatch")
    st.caption("Combine indivisible resources with divisible resources.")
    try:
        st.subheader("Indivisible Resources")
        indiv_df = st.data_editor(pd.DataFrame([
            {"name": "Diesel Turbine A", "weight": 60, "value": 180},
            {"name": "Battery B", "weight": 40, "value": 112},
        ]), num_rows="dynamic", use_container_width=True, key="hybrid_indiv_editor")
        st.subheader("Divisible Resources")
        div_df = st.data_editor(pd.DataFrame([
            {"name": "Solar Feed", "weight": 50, "value": 100},
            {"name": "Wind Feed", "weight": 30, "value": 54},
        ]), num_rows="dynamic", use_container_width=True, key="hybrid_div_editor")
        capacity = st.number_input("Total Capacity", min_value=0.0, value=100.0, step=10.0, key="hybrid_capacity")

        def clean_hybrid(df):
            output = []
            for i, row in enumerate(df.to_dict("records"), 1):
                name = str(row.get("name", "")).strip() or f"Resource {i}"
                weight, value = float(row.get("weight", 0)), float(row.get("value", 0))
                if not math.isfinite(weight) or not math.isfinite(value) or weight <= 0 or value < 0:
                    raise ValueError(f"{name}: weight must be positive and value must be non-negative.")
                output.append({"name": name, "weight": weight, "value": value})
            return output

        algorithms = st.multiselect("Algorithms", ["Naive", "Optimized", "Heuristic"],
                                    default=["Optimized", "Heuristic"])
        indivisible = clean_hybrid(indiv_df)
        divisible = clean_hybrid(div_df)
        if st.button("RUN HYBRID DISPATCH", use_container_width=True):
            funcs = {"Naive": hybrid_naive, "Optimized": hybrid_optimized, "Heuristic": hybrid_heuristic}
            rows, outputs = [], {}
            for name in algorithms:
                if name == "Naive" and len(indivisible) > 18:
                    st.warning("Naive exhaustive hybrid search was skipped because there are more than 18 indivisible items.")
                    continue
                try:
                    result, ms = timed_call(funcs[name], indivisible, divisible, capacity)
                    outputs[name] = result
                    rows.append({
                        "Algorithm": name,
                        "Total Value": result["total_value"],
                        "Subsets Checked": result.get("subsets_checked", 0),
                        "Time (ms)": ms,
                        "Guaranteed Optimal": result.get("guaranteed_optimal", name != "Heuristic"),
                    })
                except Exception as exc:
                    st.error(f"{name}: {exc}")
            st.session_state["hybrid_rows"] = rows
            st.session_state["hybrid_outputs"] = outputs
        if st.session_state.get("hybrid_rows"):
            df = pd.DataFrame(st.session_state["hybrid_rows"])
            st.subheader("Algorithm Comparison")
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.plotly_chart(
                px.bar(df, x="Algorithm", y="Total Value", color="Algorithm",
                       template="plotly_dark", title="Hybrid Dispatch Value Comparison"),
                use_container_width=True,
                key="hybrid_dispatch_comparison_chart",
            )
            for name, result in st.session_state["hybrid_outputs"].items():
                st.subheader(f"{name} — Selected Resources")
                st.metric("Total Value", f"{result['total_value']:.2f}")
                safe_name = name.lower().replace(" ", "_")
                show_table(
                    result.get("selected_resources", []),
                    f"{name} Allocation",
                    f"hybrid_{safe_name}_allocation",
                )
            st.download_button("Download Results CSV", df.to_csv(index=False),
                               "hybrid_dispatch_comparison.csv", "text/csv")
    except Exception as exc:
        st.error(f"Input or execution error: {exc}")

st.markdown("---")
st.caption("PortNexus | Resource Optimization Project")
