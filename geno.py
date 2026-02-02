import streamlit as st

st.title("🧬 Genotype Compatibility Checker")
st.write("Check genetic compatibility and understand potential outcomes")

# Educational section
with st.expander("ℹ️ What do these genotypes mean?"):
    st.write("""
    - **AA**: Normal hemoglobin (no sickle cell trait)
    - **AS**: Sickle cell trait (carrier, usually no symptoms)
    - **SS**: Sickle cell disease (can cause health complications)
    
    This tool helps you understand the likelihood of having a child with sickle cell disease.
    """)

genotypes = ["AA", "AS", "SS"]

col1, col2 = st.columns(2)
with col1:
    person1 = st.selectbox("Person 1 Genotype", genotypes)
with col2:
    person2 = st.selectbox("Person 2 Genotype", genotypes)

def calculate_offspring_probabilities(g1, g2):
    """Calculate the probability of different genotypes in offspring"""
    outcomes = {
        ("AA", "AA"): {"AA": 100, "AS": 0, "SS": 0},
        ("AA", "AS"): {"AA": 50, "AS": 50, "SS": 0},
        ("AA", "SS"): {"AA": 0, "AS": 100, "SS": 0},
        ("AS", "AS"): {"AA": 25, "AS": 50, "SS": 25},
        ("AS", "SS"): {"AA": 0, "AS": 50, "SS": 50},
        ("SS", "SS"): {"AA": 0, "AS": 0, "SS": 100},
    }
    
    # Order doesn't matter in genetics
    key = tuple(sorted([g1, g2]))
    return outcomes.get(key, {"AA": 0, "AS": 0, "SS": 0})

def get_compatibility_assessment(g1, g2):
    """Provide compatibility assessment and recommendations"""
    if g1 == "SS" and g2 == "SS":
        return {
            "status": "high_risk",
            "icon": "🔴",
            "message": "Very High Risk",
            "detail": "100% probability: All children will have sickle cell disease (SS)."
        }
    elif (g1 == "AS" and g2 == "SS") or (g1 == "SS" and g2 == "AS"):
        return {
            "status": "high_risk",
            "icon": "🔴",
            "message": "High Risk",
            "detail": "50% probability: Half of children may have sickle cell disease (SS)."
        }
    elif g1 == "AS" and g2 == "AS":
        return {
            "status": "moderate_risk",
            "icon": "🟡",
            "message": "Moderate Risk",
            "detail": "25% probability: One in four children may have sickle cell disease (SS)."
        }
    else:
        return {
            "status": "compatible",
            "icon": "🟢",
            "message": "Compatible",
            "detail": "0% probability: No children will have sickle cell disease (SS)."
        }

if st.button("Check Compatibility", type="primary"):
    assessment = get_compatibility_assessment(person1, person2)
    probabilities = calculate_offspring_probabilities(person1, person2)
    
    st.markdown("---")
    st.subheader("Results")
    
    # Display compatibility status
    if assessment["status"] == "compatible":
        st.success(f"{assessment['icon']} {assessment['message']}")
    elif assessment["status"] == "moderate_risk":
        st.warning(f"{assessment['icon']} {assessment['message']}")
    else:
        st.error(f"{assessment['icon']} {assessment['message']}")
    
    st.write(assessment['detail'])
    
    # Display probability breakdown
    st.subheader("Probability of Offspring Genotypes")
    cols = st.columns(3)
    
    for i, (genotype, prob) in enumerate(probabilities.items()):
        with cols[i]:
            st.metric(label=genotype, value=f"{prob}%")
    
    # Additional information
    st.info("""
    **Important Note**: This tool provides general information only. For personalized medical advice, 
    please consult with a healthcare provider or genetic counselor.
    """)

# Medical disclaimer at the bottom
st.markdown("---")
st.caption("""
⚠️ **Disclaimer**: This tool is for educational purposes only and does not replace 
professional genetic counseling or medical advice. Please consult a healthcare 
provider for personalized guidance.
""")