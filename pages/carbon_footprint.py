def show_page():
    import streamlit as st
    from utils.calculator import calculate_footprint
    from utils.visualizer import plot_breakdown, plot_pie_chart

    st.title("🌍 Carbon Footprint Calculator")

    st.write("Enter your farming details to calculate the carbon footprint.")

    crop = st.selectbox("Crop Type", ["Wheat", "Rice", "Corn", "Soybean", "Barley"])
    irrigation_hours = st.number_input("Irrigation Hours", min_value=0.0, step=0.1)
    irrigation_method = st.selectbox("Irrigation Method", ["Flood", "Drip", "Sprinkler", "Rainfed", "Manual"])
    fertilizer_type = st.selectbox("Fertilizer Type", ["Chemical", "Organic", "Manure", "Compost"])
    fertilizer_kg = st.number_input("Fertilizer Amount (kg)", min_value=0.0, step=0.1)
    soil_type = st.selectbox("Soil Type", ["Sandy", "Clay", "Loam"])
    weather = st.selectbox("Weather Condition", ["Dry", "Rainy", "Moderate"])
    land_area_sqft = st.number_input("Land Area (square feet)", min_value=100.0, step=10.0)

    if st.button("Calculate Footprint"):
        try:
            # Convert square feet to hectares (1 hectare = 107639.104 square feet)
            land_area = land_area_sqft / 107639.104
            total_emission, breakdown = calculate_footprint(crop, irrigation_hours, irrigation_method, fertilizer_type, fertilizer_kg, soil_type, weather, land_area)
            st.success(f"Total Carbon Footprint: {total_emission:.2f} kg CO2")
            fig = plot_breakdown(breakdown)
            st.plotly_chart(fig)
            fig_pie = plot_pie_chart(breakdown)
            st.plotly_chart(fig_pie)

            # Explanation of how carbon emissions occur
            with st.expander("How do carbon emissions occur?"):
                st.write("""
                **Carbon emissions in agriculture primarily come from two main sources:**

                1. **Irrigation Emissions**: Water pumping and distribution systems often rely on fossil fuel-powered equipment. The emissions depend on:
                   - Hours of irrigation used
                   - Crop type (different crops have different water requirements)
                   - Irrigation method efficiency (efficiency factors range from 0.4 to 1.0, where higher values indicate more efficient methods that produce fewer emissions per unit of water delivered. For example, Drip irrigation has an efficiency of 1.0, while Manual irrigation has 0.4)

                2. **Fertilizer Emissions**: Chemical fertilizers release greenhouse gases during production and application. The emissions depend on:
                   - Amount and type of fertilizer used
                   - Manufacturing processes for different fertilizer types

                **Additional factors affecting total emissions:**
                - **Soil Type**: Different soils have varying emission multipliers due to differences in carbon sequestration and microbial activity
                - **Weather Conditions**: Weather affects evaporation rates and irrigation needs, influencing overall emissions
                - **Land Area**: Larger areas naturally produce more emissions when scaled up

                The total carbon footprint is calculated by combining these factors and scaling by the land area in square feet.
                """)

            # Store in session state for other pages
            st.session_state['crop'] = crop
            st.session_state['irrigation_method'] = irrigation_method
            st.session_state['fertilizer_type'] = fertilizer_type
            st.session_state['soil_type'] = soil_type
            st.session_state['weather'] = weather
            st.session_state['land_area'] = land_area
            st.session_state['total_emission'] = total_emission
            st.session_state['breakdown'] = breakdown
        except Exception as e:
            st.error(f"Error in calculation: {str(e)}")
