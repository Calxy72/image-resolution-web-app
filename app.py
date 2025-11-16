'''import streamlit as st
import os
import subprocess
from PIL import Image
from streamlit_image_comparison import image_comparison
import uuid

# Make sure folders exist
os.makedirs("LR", exist_ok=True)
os.makedirs("results", exist_ok=True)

st.title("Super-Resolution App")

uploaded_file = st.file_uploader("Upload a low-resolution image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    # Get unique filename and path
    original_name = uploaded_file.name
    unique_id = uuid.uuid4().hex
    filename = f"{unique_id}_{original_name}"
    lr_path = os.path.join("LR", filename)
    result_filename = f"{os.path.splitext(filename)[0]}_rlt.png"
    result_path = os.path.join("results", result_filename)

    # Save uploaded file
    with open(lr_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"Image uploaded as {filename}")

    # Run test.py with image path as argument
    with st.spinner("Running super-resolution..."):
        result = subprocess.run(["python", "test.py", lr_path], capture_output=True, text=True)
        if result.returncode != 0:
            st.error("Error running test.py:")
            st.code(result.stderr)
        elif not os.path.exists(result_path):
            st.error(f"Output not found at {result_path}")
        else:
            # Display comparison slider
            lr_img = Image.open(lr_path)
            hr_img = Image.open(result_path)

            st.subheader("Low-Res vs High-Res")
            image_comparison(
                img1=lr_img,
                img2=hr_img,
                label1="Low-Resolution",
                label2="High-Resolution",
            )
'''
import streamlit as st
import os
import subprocess
from PIL import Image
from streamlit_image_comparison import image_comparison
import uuid

# Make folders if not exist
os.makedirs("LR", exist_ok=True)
os.makedirs("results", exist_ok=True)

# Page settings
st.set_page_config(page_title="Super-Resolution App", layout="wide")

# Centered Title
st.markdown("<h1 style='text-align: center; color: #2E8B57;'>✨ Super-Resolution using ESRGANs ✨</h1>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# About Section (centered)
st.markdown("""
<div style="text-align: center; font-size:18px;">
<b>Super-resolution</b> enhances image quality by adding missing details.<br><br>
<b>ESRGAN (Enhanced Super-Resolution GAN)</b> uses deep learning to create stunning high-resolution images.<br><br>
Upload your low-res image or explore sample transformations below! 🚀
</div>
""", unsafe_allow_html=True)

st.markdown("<br><hr><br>", unsafe_allow_html=True)

# Tabs for Upload and Samples
tab1, tab2 = st.tabs(["🖼️ Upload Image to ESRGAN", "🎨 Statistics about ESRGAN"])

# --------------- Upload Tab ----------------
with tab1:
    st.markdown("<h2 style='text-align: center;'>Upload Your Low-Resolution Image</h2>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Centered Upload
    upload_col1, upload_col2, upload_col3 = st.columns([1, 2, 1])
    with upload_col2:
        uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"], label_visibility="collapsed")

    if uploaded_file:
        # Save unique filename
        original_name = uploaded_file.name
        unique_id = uuid.uuid4().hex
        filename = f"{unique_id}_{original_name}"
        lr_path = os.path.join("LR", filename)
        result_filename = f"{os.path.splitext(filename)[0]}_rlt.png"
        result_path = os.path.join("results", result_filename)

        # Save file
        with open(lr_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success("✅ Image uploaded successfully!")

        # Run ESRGAN model
        with st.spinner("Enhancing image... Please wait..."):
            result = subprocess.run(["python3", "test.py", lr_path], capture_output=True, text=True)

        if result.returncode != 0:
            st.error("❌ Error running super-resolution model:")
            st.code(result.stderr)
        elif not os.path.exists(result_path):
            st.error("❌ Super-resolved output not found.")
        else:
            # Show comparison slider (centered)
            lr_img = Image.open(lr_path)
            hr_img = Image.open(result_path)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h3 style='text-align: center;'>🔍 Low-Resolution vs High-Resolution</h3>", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

            slider_col1, slider_col2, slider_col3 = st.columns([1, 2, 1])
            with slider_col2:
                image_comparison(
                    img1=lr_img,
                    img2=hr_img,
                    label1="Low-Resolution",
                    label2="High-Resolution",
                )

# --------------- Sample Results Tab ----------------
with tab2:
    st.markdown("<h2 style='text-align: center;'>Statistics from ESRGAN</h2>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    figure_folder = "figures"
    sample_pairs = []
    st.image('figures/architecture.jpg',caption='Architecture that we used for the ESRGAN', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=True)
    st.image('figures/RRDB.png',caption='Architecture that we used in RRDBs', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=True)
    st.image('figures/patch_a.png', caption='PSNR when 16 RRDBs are used', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=False)
    st.image('figures/patch_b.png', caption='PSNR when 23 RRDBs are used', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=False)
    st.image('figures/train_deeper_neta.png', caption='SSIM when 16 RRDBs are used', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=False)
    st.image('figures/train_deeper_netb.png', caption='SSIM when 23 RRDBs are used', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=False)
    st.image('figures/qualitative_cmp_01.jpg', caption='QUalitative comparision with other GANs in the industry', width=None, use_column_width=None, clamp=False, channels="RGB", output_format="auto",use_container_width=False)
    # Find sample pairs in figures folder
    for file in os.listdir(figure_folder):
        if "_lr" in file:
            base_name = file.replace("_lr", "").split(".")[0]
            lr_path = os.path.join(figure_folder, f"{base_name}_lr.png")
            hr_path = os.path.join(figure_folder, f"{base_name}_hr.png")
            if os.path.exists(lr_path) and os.path.exists(hr_path):
                sample_pairs.append((lr_path, hr_path))

    # Show 2 samples per row
    if sample_pairs:
        for i in range(0, len(sample_pairs), 2):
            cols = st.columns(2)
            for idx, (lr_path, hr_path) in enumerate(sample_pairs[i:i+2]):
                with cols[idx]:
                    st.markdown(f"<h4 style='text-align: center;'>Sample {i + idx + 1}</h4>", unsafe_allow_html=True)
                    slider_col1, slider_col2, slider_col3 = st.columns([1, 2, 1])
                    with slider_col2:
                        image_comparison(
                            img1=Image.open(lr_path),
                            img2=Image.open(hr_path),
                            label1="Low-Resolution",
                            label2="High-Resolution",
                        )
    else:
        st.info("No sample images found in 'figures' folder.")

# --------------- Footer ----------------
st.markdown("<br><hr><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; font-size:16px;">
Made with ❤️ using Streamlit and ESRGANs
</div>
""", unsafe_allow_html=True)
