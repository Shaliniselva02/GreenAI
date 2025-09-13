def show_page():
    import streamlit as st
    from utils.recommender import get_recommendations

    st.title("🌱 Green Alternatives")

    if 'irrigation_method' in st.session_state and 'fertilizer_type' in st.session_state:
        irrigation_method = st.session_state['irrigation_method']
        fertilizer_type = st.session_state['fertilizer_type']
        
        # Get emission data if available
        total_emission = st.session_state.get('total_emission')
        breakdown = st.session_state.get('breakdown')
        
        recommendations = get_recommendations(irrigation_method, fertilizer_type, total_emission, breakdown)
        
        if total_emission is not None:
            st.write(f"Based on your carbon footprint of {total_emission:.2f} kg CO2, here are personalized recommendations to reduce your emissions:")
        else:
            st.write("Based on your farming practices, here are some recommendations to reduce your carbon footprint:")
        
        for rec in recommendations:
            st.write(f"- {rec}")
    else:
        st.warning("Please calculate your carbon footprint first on the Carbon Footprint page.")
