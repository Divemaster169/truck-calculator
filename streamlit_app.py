import streamlit as st

st.title("🚛 Truck Profit Calculator (No Tolls)")

# Inputs
miles = st.number_input("Loaded Miles", min_value=0.0)
deadhead = st.number_input("Deadhead Miles", min_value=0.0)
gallons = st.number_input("Gallons Used", min_value=0.0)
fuel_price = st.number_input("Fuel Price ($)", min_value=0.0)
rate = st.number_input("Rate Per Mile ($)", min_value=0.0)
truck_payment = st.number_input("Truck Payment ($)", min_value=0.0)
maintenance = st.number_input("Maintenance Estimate ($)", min_value=0.0)

if st.button("Calculate"):
    total_miles = miles + deadhead

    if total_miles > 0 and gallons > 0:
        mpg = total_miles / gallons
        fuel_cost = gallons * fuel_price
        cost_per_mile = fuel_cost / total_miles

        gross_revenue = miles * rate

        total_expenses = fuel_cost + truck_payment + maintenance
        net_profit = gross_revenue - total_expenses

        true_cost_per_mile = total_expenses / total_miles

        st.subheader("Results")

        st.write(f"MPG: {mpg:.2f}")
        st.write(f"Total Miles: {total_miles:.2f}")
        st.write(f"Fuel Cost: ${fuel_cost:.2f}")
        st.write(f"Fuel Cost Per Mile: ${cost_per_mile:.2f}")

        st.write("---")

        st.write(f"Gross Revenue: ${gross_revenue:.2f}")
        st.write(f"Total Expenses: ${total_expenses:.2f}")
        st.write(f"Net Profit: ${net_profit:.2f}")
        st.write(f"True Cost Per Mile: ${true_cost_per_mile:.2f}")

    else:
        st.error("Enter valid miles and gallons.")
