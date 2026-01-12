import streamlit as st
from data import stations

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Optimized Cost Railway Confirmed Seat Assistance",
    layout="centered"
)

# -------------------- HEADER / HERO SECTION --------------------
st.markdown(
    """
    <h1 style="text-align:center;">🚆 Optimized Cost Railway Confirmed Seat Assistance</h1>
    <p style="text-align:center; font-size:16px;">
    A decision-support system to improve confirmed ticket availability using cost-optimised station pairing
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# -------------------- OVERVIEW --------------------
st.subheader("Overview")
st.write(
    """
    In Indian Railways, ticket availability depends on the **boarding–destination station pair**, not only on the train.
    When tickets are unavailable for a selected pair, **alternative station combinations on the same train may still offer confirmed seats**.

    This system identifies such alternatives while ensuring:
    - minimum travel distance,
    - optimal ticket cost,
    - efficient seat utilisation.
    """
)

# -------------------- KEY BENEFITS --------------------
st.subheader("Key Benefits")
st.markdown(
    """
    - Avoids unnecessary route extensions  
    - Reduces excess ticket cost  
    - Improves fairness in seat utilisation  
    - Provides practical and relevant booking alternatives  
    """
)

# -------------------- DETAILED CONTENT (COLLAPSIBLE) --------------------
with st.expander("📖 Background & Booking Strategy"):
    st.write(
        """
        Most third-party railway ticketing platforms extend boarding and destination stations
        or split journeys using intermediate stations.

        However, aggressive extensions often:
        - increase total travel distance,
        - increase ticket cost,
        - block seat availability for intermediate passengers.

        This project focuses on **optimising these strategies** using distance-based constraints,
        rather than blindly expanding routes.
        """
    )

with st.expander("🧠 Algorithm Explanation"):
    st.write(
        """
        The Optimised Route Generation Algorithm:
        - computes inter-station distances,
        - generates feasible boarding–destination combinations,
        - filters over-extended routes,
        - ranks results based on minimum travel distance (cost).

        The goal is not to generate more options, but **better and more relevant options**.
        """
    )

with st.expander("⚠️ Scope & Limitations"):
    st.write(
        """
        - Demonstrated using Train No. 20804
        - No real-time IRCTC API integration
        - Generates optimised possible outcomes only
        - Users must manually verify availability on IRCTC

        The single-train scope is intentional due to distance-based optimisation.
        """
    )

with st.expander("🕒 Project Timeline & Originality"):
    st.write(
        """
        **Project Timeline:**  
        01-11-2024 to 30-12-2024

        At the time of development, major platforms did not publicly expose
        distance- and cost-optimised station-pair suggestions using constrained route expansion.

        This project presents an independent, optimisation-focused refinement of
        existing booking approaches.

        Supporting communication records and comparative observations
        are available if required.
        """
    )

# -------------------- INPUT SECTION --------------------
st.subheader("🚉 Select Journey Stations")

station_names = [s[1] for s in stations]

boarding_station = st.selectbox("Boarding Station", station_names)
destination_station = st.selectbox("Destination Station", station_names)

# -------------------- PROCESSING & RESULTS --------------------
if st.button("🔍 Find Optimised Routes"):

    boarding_id = station_names.index(boarding_station) + 1
    destination_id = station_names.index(destination_station) + 1

    if boarding_id >= destination_id:
        st.error("Destination must be after the boarding station.")
    else:
        results = []

        for i in range(boarding_id):
            for j in range(destination_id - 1, len(stations)):
                start = stations[i]
                end = stations[j]
                distance = end[2] - start[2]

                results.append({
                    "Route": f"{start[1]} → {end[1]}",
                    "Distance (km)": distance
                })

        results = sorted(results, key=lambda x: x["Distance (km)"])

        st.subheader("📊 Optimised Route Options")
        st.table(results[:15])

        st.caption(
            "Results are sorted by minimum travel distance (cost). "
            "Real-time availability must be verified on IRCTC."
        )