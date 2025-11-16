import streamlit as st

st.title("📊 Model Statistics")

st.write("Here are some performance statistics of the Super-Resolution model:")

# Display your statistics images
st.image("figures/patch_a.png", caption="Training Loss Curve", use_column_width=True)
st.image("figures/patch_b.png", caption="Validation PSNR over Epochs", use_column_width=True)
st.image("figures/RRDB.png", caption="SSIM Scores across Datasets", use_column_width=True)
st.image("figures/train_deeper_neta.png", caption="SSIM Scores across Datasets", use_column_width=True)
st.image("figures/train_deeper_netb.png", caption="SSIM Scores across Datasets", use_column_width=True)