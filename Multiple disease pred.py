# -*- coding: utf-8 -*-
"""
Multiple Disease Prediction System
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu
import base64


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Multiple Disease Prediction",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- BACKGROUND FUNCTION ----------------
def set_bg(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/webp;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# ---------------- SIDEBAR STYLE ----------------
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.35) !important;
    backdrop-filter: blur(8px);
}
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR MENU ----------------
with st.sidebar:
    selected = option_menu(
        " Multiple Disease Prediction System",
        ["Diabetes", "Heart Disease", "Parkinsons"],
        icons=["activity", "heart", "person"],
        default_index=0
    )


st.title("Multiple Disease Prediction System")


# ---------------- LOAD MODELS ----------------
diabetes_model = pickle.load(open(
    "E:/G_colab/Deploying ML-Projects/Multiple disease prediction system/diabetes_model.sav", "rb"))

heart_model = pickle.load(open(
    "E:/G_colab/Deploying ML-Projects/Multiple disease prediction system/heart_model.sav", "rb"))

parkinsons_model = pickle.load(open(
    "E:/G_colab/Deploying ML-Projects/Multiple disease prediction system/parkinsons_model (1).sav", "rb"))


# =========================================================
# 🩺 DIABETES PAGE
# =========================================================
if selected == "Diabetes":

    set_bg("C:/Users/maitr/Downloads/istockphoto-2213536123-612x612.jpg")

    st.subheader("Diabetes Prediction")

    col1, col2, col3 = st.columns(3)

    with col1:
        pregnancies = st.text_input("Pregnancies")

    with col2:
        glucose = st.text_input("Glucose")

    with col3:
        bp = st.text_input("Blood Pressure")

    with col1:
        skin = st.text_input("Skin Thickness")

    with col2:
        insulin = st.text_input("Insulin")

    with col3:
        bmi = st.text_input("BMI")

    with col1:
        dpf = st.text_input("Diabetes Pedigree Function")

    with col2:
        age = st.text_input("Age")

    result = ""

    if st.button("Diabetes Test Result"):
        input_data = list(map(float, [
            pregnancies, glucose, bp, skin,
            insulin, bmi, dpf, age
        ]))

        prediction = diabetes_model.predict([input_data])

        if prediction[0] == 1:
            result = "Person is Diabetic"
        else:
            result = "Person is Not Diabetic"

    st.success(result)


# =========================================================
# ❤️ HEART PAGE
# =========================================================
elif selected == "Heart Disease":

    set_bg("C:/Users/maitr/Downloads/heart image 1.jpg")

    st.subheader("Heart Disease Prediction")

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.text_input("Age")

    with col2:
        sex = st.text_input("Sex")

    with col3:
        cp = st.text_input("Chest Pain Type")

    with col1:
        trestbps = st.text_input("Resting BP")

    with col2:
        chol = st.text_input("Cholesterol")

    with col3:
        fbs = st.text_input("Fasting Blood Sugar")

    with col1:
        restecg = st.text_input("Rest ECG")

    with col2:
        thalach = st.text_input("Max Heart Rate")

    with col3:
        exang = st.text_input("Exercise Angina")

    with col1:
        oldpeak = st.text_input("Oldpeak")

    with col2:
        slope = st.text_input("Slope")

    with col3:
        ca = st.text_input("Major Vessels")

    with col1:
        thal = st.text_input("Thal")

    result = ""

    if st.button("Heart Test Result"):

        input_data = list(map(float, [
            age, sex, cp, trestbps, chol, fbs,
            restecg, thalach, exang, oldpeak,
            slope, ca, thal
        ]))

        prediction = heart_model.predict([input_data])

        if prediction[0] == 1:
            result = "Person Has Heart Disease"
        else:
            result = "Person Does Not Have Heart Disease"

    st.success(result)


# =========================================================
# 🧠 PARKINSONS PAGE
# =========================================================
elif selected == "Parkinsons":

    set_bg("C:/Users/maitr/Downloads/download park image.webp")

    st.subheader("Parkinson’s Disease Prediction")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        
        MDVP_Fo = st.text_input("MDVP:Fo(Hz)", key="fo")
        
    with col2:
        
        MDVP_Fhi = st.text_input("MDVP:Fhi(Hz)", key="fhi")
        
    with col3:    
        
        MDVP_Flo = st.text_input("MDVP:Flo(Hz)", key="flo")
        
    with col4:   
        
        MDVP_Jitter_percent = st.text_input("MDVP:Jitter(%)", key="jitter_percent")
        
    with col5: 
        
        MDVP_Jitter_Abs = st.text_input("MDVP:Jitter(Abs)", key="jitter_abs")
        
    with col1:
        
        MDVP_RAP = st.text_input("MDVP:RAP", key="rap")
        
    with col2:
        
        MDVP_PPQ = st.text_input("MDVP:PPQ", key="ppq")
        
    with col3:    
        
        Jitter_DDP = st.text_input("Jitter:DDP", key="ddp")
        
    with col4:   
        
        MDVP_Shimmer = st.text_input("MDVP:Shimmer", key="shimmer")
        
    with col5: 
        
        MDVP_Shimmer_dB = st.text_input("MDVP:Shimmer(dB)", key="shimmer_db")
        
    with col1:
        
        Shimmer_APQ3 = st.text_input("Shimmer:APQ3", key="apq3")
        
    with col2:
        
        Shimmer_APQ5 = st.text_input("Shimmer:APQ5", key="apq5")
        
    with col3:    
        
        MDVP_APQ = st.text_input("MDVP:APQ", key="apq")
        
    with col4:   
        
        Shimmer_DDA = st.text_input("Shimmer:DDA", key="dda")
        
    with col5: 
        
        NHR = st.text_input("NHR", key="nhr")
        
    with col1:
        
        HNR = st.text_input("HNR", key="hnr")
        
    with col2:
        
        status = st.text_input("status")
        
    with col3:    
        
        MDVP_APQ = st.text_input("MDVP:APQ")
        
    with col4:   
        
        DFA = st.text_input("DFA")
        

    result = ""

    if st.button("Parkinson’s Test Result"):

        input_data = list(map(float, [
    MDVP_Fo,
    MDVP_Fhi,
    MDVP_Flo,
    MDVP_Jitter_percent,
    MDVP_Jitter_Abs,
    MDVP_RAP,
    MDVP_PPQ,
    Jitter_DDP,
    MDVP_Shimmer,
    MDVP_Shimmer_dB,
    Shimmer_APQ3,
    Shimmer_APQ5,
    MDVP_APQ,
    Shimmer_DDA,
    NHR,
    HNR,
    RPDE,
    DFA,
    spread1,
    spread2,
    D2,
    PPE
]))
        prediction = parkinsons_model.predict([input_data])

        if prediction[0] == 1:
            result = "Person Has Parkinson’s Disease"
        else:
            result = "Person Does Not Have Parkinson’s"

    st.success(result)


# ---------------- FOOTER ----------------
st.success("App Loaded Successfully ✅")