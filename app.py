import streamlit as st

st.set_page_config(
    page_title="PortNexus | CS 201 Algorithm Design",
    page_icon="🚢",
    layout="wide",
)

st.sidebar.title("🚢 PortNexus Terminal")
st.sidebar.markdown("**Course:** Algorithm Design (CS 201)")
st.sidebar.divider()

choice = st.sidebar.radio(
    "Select Project Module:",
    [
        "🏠 Project Overview",
        "📦 Case 1: Sorting & Searching",
        "⚖️ Case 2: Cargo Allocation (Knapsack)",
        "🏗️ Case 3: Crane & Yard Combinatorics",
        "🔍 Case 4: TOS Code Audit",
    ],
)

if choice == "🏠 Project Overview":
    st.title("🚢 PortNexus Automated Container Terminal")
    st.subheader("Algorithm Design Project (CS 201) — Fall 2026-2027")
    st.markdown("""
    **System Modules:**
    - **Case 1 (Manifest & Vessel Pipeline):** Berth priority sorting, duplicate Bill-of-Lading detection ($N_0$), hazardous cargo registry lookup ($q$), and gate check-in merging.
    - **Case 2 (Stowage & Bulk Allocation):** Fractional Knapsack, Hybrid Exact Dispatch, 0/1 Knapsack stress-testing, and Dual-Barge load balancing.
    - **Case 3 (Gantry Crane & Combinatorics):** Tower of Hanoi re-marshaling, cable wear induction, AGV path redundancies, and Divide-and-Conquer min-max extremes.
    - **Case 4 (TOS Firmware Audit):** Asymptotic analysis ($\Theta$), infinite-loop defect patching, and exponential-to-polynomial optimization.
    """)

elif choice == "📦 Case 1: Sorting & Searching":
    from Case_1.page import show_page
    show_page()

elif choice == "⚖️ Case 2: Cargo Allocation (Knapsack)":
    try:
        from Case_2.page import show_page
        show_page()
    except ImportError:
        st.info("⏳ Case 2 module is currently being integrated by Person 2.")

elif choice == "🏗️ Case 3: Crane & Yard Combinatorics":
    try:
        from Case_3.page import show_page
        show_page()
    except ImportError:
        st.info("⏳ Case 3 module is currently being integrated by Person 3.")

elif choice == "🔍 Case 4: TOS Code Audit":
    try:
        from Case_4.page import show_page
        show_page()
    except ImportError:
        st.info("⏳ Case 4 module is currently being integrated by Person 4.")