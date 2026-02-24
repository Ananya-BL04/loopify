import streamlit as st

# Page settings
st.set_page_config(
    page_title="Loopify",
    page_icon="♻️",
    layout="centered"
)

# Title Section
st.title("♻️ Loopify: Circular Economy Marketplace")
st.caption("Estimate the fair market value of your used device")

st.divider()

# Input Section
st.subheader("📱 Device Details")

col1, col2 = st.columns(2)

with col1:
    device = st.text_input("Device Name", placeholder="e.g. iPhone 12")
    brand = st.text_input("Brand", placeholder="e.g. Apple")

    original_price = st.number_input(
        "Original Price (₹)",
        min_value=0,
        step=1000
    )

    ram = st.selectbox(
        "RAM (GB)",
        [2, 4, 6, 8, 12, 16]
    )

    storage = st.selectbox(
        "Storage (GB)",
        [32, 64, 128, 256, 512]
    )

with col2:
    age = st.number_input(
        "Age of Device (years)",
        min_value=0,
        step=1
    )

    condition = st.selectbox(
        "Condition",
        ["Excellent", "Good", "Average", "Poor"]
    )

    usage = st.selectbox(
        "Usage Level",
        ["Low", "Moderate", "Heavy"]
    )

    network = st.radio(
        "Network Support",
        ["4G", "5G"]
    )

# Image Upload Section
st.divider()
st.subheader("📸 Upload Device Image")

uploaded_image = st.file_uploader(
    "Upload an image of your device",
    type=["jpg", "jpeg", "png"]
)

if uploaded_image:
    st.image(uploaded_image, caption="Uploaded Device Image", use_column_width=True)

st.divider()

# Button
if st.button("🚀 Estimate Price", use_container_width=True):

    price = original_price

    # Depreciation based on age
    if age > 0:
        price *= (0.85 ** age)

    # Condition impact
    condition_factor = {
        "Excellent": 1.0,
        "Good": 0.9,
        "Average": 0.75,
        "Poor": 0.6
    }

    # Usage impact
    usage_factor = {
        "Low": 1.0,
        "Moderate": 0.9,
        "Heavy": 0.8
    }

    # RAM impact
    if ram >= 12:
        price *= 1.08
    elif ram >= 8:
        price *= 1.05
    elif ram <= 4:
        price *= 0.95

    # Storage impact
    if storage >= 256:
        price *= 1.07
    elif storage >= 128:
        price *= 1.04

    # Network impact
    if network == "5G":
        price *= 1.05

    # Apply condition & usage
    price *= condition_factor[condition]
    price *= usage_factor[usage]

    st.success(f"💰 Estimated Resale Price: ₹{price:,.0f}")

    st.info("This price is calculated based on depreciation, condition, usage, RAM, storage, and network support.")

    st.balloons()
