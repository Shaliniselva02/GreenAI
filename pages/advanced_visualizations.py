def show_page():
    import streamlit as st
    import pandas as pd
    from utils.visualizer import plot_pie_chart, plot_trend_chart, plot_comparison_chart
    import datetime

    st.title("📊 Advanced Visualizations")

    # Example: Pie chart of last calculation breakdown
    if 'breakdown' in st.session_state:
        st.subheader("Carbon Footprint Breakdown (Pie Chart)")
        fig = plot_pie_chart(st.session_state['breakdown'])
        st.plotly_chart(fig)
    else:
        st.info("Calculate your carbon footprint first to see breakdown charts.")

    # Example: Trend chart (simulate monthly data)
    st.subheader("Carbon Footprint Trend Over Time (Simulated)")
    today = datetime.date.today()
    dates = [today - datetime.timedelta(days=30*i) for i in range(6)][::-1]
    # Simulated values around last total emission
    base = st.session_state.get('total_emission', 100)
    values = [base * (0.9 + 0.2*i/5) for i in range(6)]
    fig2 = plot_trend_chart(dates, values)
    st.plotly_chart(fig2)

    # Example: Comparison chart of scenarios
    st.subheader("Emission Comparison Across Scenarios (Simulated)")
    scenarios = {
        "Current": base,
        "Drip Irrigation": base * 0.7,
        "Organic Fertilizer": base * 0.6,
        "Solar Pumps": base * 0.5
    }
    fig3 = plot_comparison_chart(scenarios)
    st.plotly_chart(fig3)
