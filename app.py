import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_icon="*", page_title="Heart Disease Prediction", layout="wide") 

with st.sidebar:
    st.title("Heart Disease Prediction")
    st.image("https://www.creative-diagnostics.com/upload/image/heart-disease-and-risk-factors.png", width=250)
    st.info("This app predicts whether a patient has heart disease or not based on their medical history.")

    st.markdown("### Instructions:")
    st.markdown("1. Enter the patient's details in the input fields.")
    st.markdown("2. Click the 'Predict' button to see the result.")
    
    st.markdown("### Note:")
    st.markdown("- The prediction is based on a machine learning model trained on a dataset of heart disease patients.")
    st.markdown("- The model's accuracy may vary, and it is always recommended to consult with a healthcare professional .")   
    
    st.markdown("### Disclaimer: ⚠️")
    st.markdown("This app is for educational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment.")
   
    st.markdown("### Contact: ")
    st.markdown("For any questions or feedback, please contact us at [abusufiyantechsak@gmail.com]")
    st.markdown("### Follow us on [LinkedIn](https://www.linkedin.com/in/abu-sufiyan-822b9827b/) for more updates and projects.")
    

    
df=pd.read_csv("cleaned_data.csv")

with open("LOG_model.jobliib", "rb") as file:
    model = joblib.load(file)

    st.header("Enter Patient Details")

    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("AGE", min_value=1, max_value=100, step=5)
        gender = st.radio("GENDER", options=["Male", "Female","Others"], horizontal=True)
        gender = 1 if gender == "Male" else 0 if gender == "Female" else 2
        d={"Typical Angina": 0, "Atypical Angina": 1, "Non-Anginal Pain": 2,}
        chest_pain_type = st.selectbox("CHEST PAIN TYPE", options=list(d.keys()))
        chest_pain_type = d[chest_pain_type]
        resting_blood_pressure = st.number_input("RESTING BLOOD PRESSURE", min_value=50, max_value=250, step=10)
        cholesterol = st.number_input("CHOLESTEROL", min_value=50, max_value=600, step=10)
        fbs= st.radio("FASTING BLOOD SUGAR ", options=["Yes", "No"], horizontal=True)
        fbs = 1 if fbs == "Yes" else 0
        

    with col2:
        d1={"Normal": 0, "having ST_T wave abnormality": 1, "Left ventricular hypertrophy": 2}
        rest_ecg = st.selectbox("REST ECG", options=list(d1.keys()))
        rest_ecg = d1[rest_ecg]
        max_heart_rate = st.number_input("MAX HEART RATE", min_value=50, max_value=250, step=5)
        exang=st.radio("EXERCISE INDUCED ANGINA", options=["Yes", "No"], horizontal=True)
        exang = 1 if exang == "Yes" else 0
        oldpeak = st.number_input("OLDPEAK", min_value=0.0, max_value=10.0, step=0.1)
        d2 = {"upsloping": 0, "flat": 1, "downsloping": 2}
        slope = st.selectbox("SLOPE", options=list(d2.keys()))
        slope = d2[slope]
        num_vessels = st.selectbox("NUMBER OF VESSELS", options=[0, 1, 2, 3])
        d3={"Normal":1,"fixed defect":2,"reversable defect":3 }
        thal = st.selectbox("THAL", options=list(d3.keys()))
        thal = d3[thal]

    if st.button("Predict"):
        data = [[age, gender, chest_pain_type, resting_blood_pressure, cholesterol, fbs, rest_ecg, max_heart_rate, exang, oldpeak, slope, num_vessels, thal]]
        pred= model.predict(data)[0]
        st.write("Prediction:", pred)


        if pred == 0:
            st.subheader("Low Risk of Heart Disease")
            st.image("Images/Heart1.jpeg",width=200)
            st.write("The patient is predicted to have a low risk of heart disease based on the provided medical history.") 
            st.write("It is important to maintain a healthy lifestyle, including regular exercise, a balanced diet, and avoiding smoking, to further reduce the risk of heart disease.")
            st.write("However, it is always recommended to consult with a healthcare professional for a comprehensive evaluation and personalized advice regarding heart health.")
        else:
            st.subheader("High Risk of Heart Disease")
            st.image("Images/images.jpeg",width=200)
            st.write("The patient is predicted to have a high risk of heart disease based on the provided medical history.")    
            st.write("It is crucial for the patient to seek medical attention and undergo further evaluation by a healthcare professional. They may recommend lifestyle changes, medications, or additional tests to manage and reduce the risk of heart disease.")
            st.write("Early intervention and proper management can significantly improve the patient's heart health and overall well-being.")
            st.write("Remember, heart disease is a serious condition, and early detection and intervention are key to managing and reducing its impact on your health.")
    

    
    with st.container(border=True):   
        st.markdown("### Feedback Form:")
        name = st.text_input("Name",placeholder="Enter your name")
        email = st.text_input("Email",placeholder="Enter your email")
        message = st.text_area("Message",placeholder="Enter your feedback")
        if st.button("Submit Feedback"):
            st.success("Thank you for your feedback! We appreciate your input and will use it to improve our app.")
        

    
    with st.container(border=True):
        st.markdown("<h4 style='text-align:center;'>Connect with me</h4>", unsafe_allow_html=True)
        st.markdown("""<div style="text-align:center; margin-top:20px;"><a href="https://www.linkedin.com/in/abu-sufiyan-822b9827b/" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="40"style="margin: 0 45px;"></a><a href="https://github.com/abusufiyan7518" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/25/25231.png" width="40"style="margin: 0 45px"></a><a href="https://www.instagram.com/abu_sufiyan.19/" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/2111/2111463.png" width="40"style="margin: 0 45px"></a></div>""", unsafe_allow_html=True)

    
