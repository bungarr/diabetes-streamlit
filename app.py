import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open("model_diabetes.pkl", "rb"))

st.title("Aplikasi Prediksi Diabetes")

st.write("Masukkan data pasien:")

age = st.number_input("Age", 1, 120)

gender = st.selectbox("Gender", ["Male", "Female"])
polyuria = st.selectbox("Polyuria", ["Yes", "No"])
polydipsia = st.selectbox("Polydipsia", ["Yes", "No"])
sudden_weight_loss = st.selectbox("Sudden Weight Loss", ["Yes", "No"])
weakness = st.selectbox("Weakness", ["Yes", "No"])
polyphagia = st.selectbox("Polyphagia", ["Yes", "No"])
genital_thrush = st.selectbox("Genital Thrush", ["Yes", "No"])
visual_blurring = st.selectbox("Visual Blurring", ["Yes", "No"])
itching = st.selectbox("Itching", ["Yes", "No"])
irritability = st.selectbox("Irritability", ["Yes", "No"])
delayed_healing = st.selectbox("Delayed Healing", ["Yes", "No"])
partial_paresis = st.selectbox("Partial Paresis", ["Yes", "No"])
muscle_stiffness = st.selectbox("Muscle Stiffness", ["Yes", "No"])
alopecia = st.selectbox("Alopecia", ["Yes", "No"])
obesity = st.selectbox("Obesity", ["Yes", "No"])

def encode(x):
    return 1 if x == "Yes" else 0

data = pd.DataFrame([[
    age,
    1 if gender == "Male" else 0,
    encode(polyuria),
    encode(polydipsia),
    encode(sudden_weight_loss),
    encode(weakness),
    encode(polyphagia),
    encode(genital_thrush),
    encode(visual_blurring),
    encode(itching),
    encode(irritability),
    encode(delayed_healing),
]])

if st.button("Prediksi"):
    hasil = model.predict(data)
    if hasil[0] == 1:
        st.error("POSITIF Diabetes")
    else:
        st.success("NEGATIF Diabetes")