import streamlit as st

def render_ui(cpu, ram, disk, pred, confidence, history_df):

    st.title("🧠 AI System Monitor")

    # Metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CPU", f"{cpu}%")
    c2.metric("RAM", f"{ram}%")
    c3.metric("DISK", f"{disk}%")
    c4.metric("Confidence", f"{confidence*100:.1f}%")

    st.write("##")

    # Layout
    left, right = st.columns([1, 2])

    with left:
        st.subheader("AI Diagnosis")

        if pred == 0:
            st.success("System Stable")
        elif pred == 1:
            st.warning("Moderate Load")
        else:
            st.error("High Risk")

        st.progress(int(cpu))

        st.subheader("Analysis")
        st.write(f"CPU: {cpu}%")
        st.write(f"RAM: {ram}%")
        st.write(f"Disk: {disk}%")

    with right:
        st.subheader("Performance")
        st.line_chart(history_df, use_container_width=True)

    st.write("##")

    # Explanation
    st.subheader("What is happening?")
    st.info(f"""
    This app reads system data in real time.

    CPU: {cpu}%  
    RAM: {ram}%  
    Disk: {disk}%  

    These values are passed to a machine learning model
    to predict system health.
    """)