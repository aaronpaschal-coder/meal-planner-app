
import streamlit as st

# Title
st.title("Weekly Anti-Inflammatory Meal Planner")

# Description
st.write("""
This simple app generates a weekly meal plan based on your fitness goals:
- High protein (~230g/day)
- Anti-inflammatory foods
- Testosterone-boosting ingredients
- Friday is a cheat day 🍕
""")

# Button to generate meal plan
if st.button("Generate Meal Plan"):
    # Sample meal plan (static for simplicity)
    meal_plan = {
        "Monday": ["Eggs + Spinach + Avocado", "Grilled Salmon + Quinoa + Kale", "Greek Yogurt + Berries", "Chicken + Asparagus + Wild Rice"],
        "Tuesday": ["Protein Smoothie", "Turkey Burger + Sweet Potatoes", "Hard-Boiled Eggs + Apple", "Shrimp Stir-Fry"],
        "Wednesday": ["Eggs + Toast + Greens", "Salmon Bowl", "Yogurt + Walnuts", "Grilled Chicken + Broccoli"],
        "Thursday": ["Smoothie + Chia", "Chicken + Quinoa", "Cottage Cheese + Berries", "Shrimp + Veggies"],
        "Friday": ["Cheat Day! Enjoy your favorites 🍔🍕"],
        "Saturday": ["Eggs + Avocado", "Salmon + Sweet Potatoes", "Greek Yogurt + Fruit", "Chicken Stir-Fry"],
        "Sunday": ["Smoothie Bowl", "Turkey + Rice Bowl", "Boiled Eggs + Apple", "Grilled Fish + Greens"]
    }

    grocery_list = [
        "Eggs", "Spinach", "Avocado", "Salmon", "Quinoa", "Kale", "Greek Yogurt", "Berries",
        "Chicken", "Asparagus", "Wild Rice", "Protein Powder", "Sweet Potatoes", "Apples",
        "Shrimp", "Broccoli", "Cottage Cheese", "Chia Seeds", "Olive Oil", "Garlic", "Onions",
        "Walnuts", "Leafy Greens", "Pomegranate Juice"
    ]

    # Display meal plan
    st.subheader("7-Day Meal Plan")
    for day, meals in meal_plan.items():
        st.markdown(f"**{day}**")
        for meal in meals:
            st.write(f"- {meal}")

    # Display grocery list
    st.subheader("Grocery List")
    for item in grocery_list:
        st.write(f"- {item}")

    st.success("Meal plan generated! You can copy this or export it manually.")
