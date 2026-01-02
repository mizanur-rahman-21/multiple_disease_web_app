# -*- coding: utf-8 -*-
"""
Created on Fri Jan  2 17:55:56 2026

@author: MIZANUR RAHMAN
"""


import pickle
import streamlit as st
from streamlit_option_menu import option_menu


# Loading the saved models
diabetes_model = pickle.load(open('diabetes.sav', 'rb'))

heart_disease_model = pickle.load(open('heart.sav', 'rb'))

parkinsons_model = pickle.load(open('parkinsons.sav', 'rb'))



# sidebar for navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                          ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
                          icons=['activity', 'heart', 'person'],
                          default_index=0)
    
    
    
    
    
# Diabetes Prediction Page
if (selected == 'Diabetes Prediction'):
    # Page title [11]
    st.title('Diabetes Prediction using ML')
    
    # Getting the input data from the user using columns [12, 13]
    col1, col2, col3 = st.columns(3)
    
    with col1:
        Pregnancies = st.text_input('Number of Pregnancies')
    with col2:
        Glucose = st.text_input('Glucose Level')
    with col3:
        BloodPressure = st.text_input('Blood Pressure value')
    with col1:
        SkinThickness = st.text_input('Skin Thickness value')
    with col2:
        Insulin = st.text_input('Insulin Level')
    with col3:
        BMI = st.text_input('BMI value')
    with col1:
        DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
    with col2:
        Age = st.text_input('Age of the Person')

    # Code for Prediction [14]
    diab_diagnosis = ''

    # Creating a button for Prediction 
    if st.button('Diabetes Test Result'):
        # Passing input values to the model 
        diab_prediction = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
        
        if (diab_prediction == 1):
            diab_diagnosis ='The person is diabetic'
        else:
            diab_diagnosis = 'The person is not diabetic'
            
    st.success(diab_diagnosis) 

# Heart Disease Prediction Page
if (selected == 'Heart Disease Prediction'):
    
    # Page title
    st.title('Heart Disease Prediction using ML')
    
    # Creating columns for input fields to make it compact 
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.number_input('Age', min_value=0, step=1)
    with col2:
        sex = st.number_input('Sex (1=Male, 0=Female)', min_value=0, max_value=1, step=1)
    with col3:
        cp = st.number_input('Chest Pain types', min_value=0, step=1)
    with col1:
        trestbps = st.number_input('Resting Blood Pressure', min_value=0)
    with col2:
        chol = st.number_input('Serum Cholestoral in mg/dl', min_value=0)
    with col3:
        fbs = st.number_input('Fasting Blood Sugar > 120 mg/dl (1=True, 0=False)', min_value=0, max_value=1)
    with col1:
        restecg = st.number_input('Resting Electrocardiographic results', min_value=0)
    with col2:
        thalach = st.number_input('Maximum Heart Rate achieved', min_value=0)
    with col3:
        exang = st.number_input('Exercise Induced Angina (1=Yes, 0=No)', min_value=0, max_value=1)
    with col1:
       oldpeak = st.number_input('ST depression induced by exercise')
    with col2:
        slope = st.number_input('Slope of the peak exercise ST segment', min_value=0)
    with col3:
        ca = st.number_input('Major vessels colored by flourosopy', min_value=0)
    with col1:
        thal = st.number_input('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect', min_value=0)

    # Code for Prediction 
    heart_diagnosis = ''
    
    # Creating a button for Prediction 
    if st.button('Heart Disease Test Result'):
        # Prediction logic using the loaded model
        # All inputs are passed as a list in a specific order 
        heart_prediction = heart_disease_model.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])                          
        
        if (heart_prediction == 1):
            heart_diagnosis = 'The person is having heart disease'
        else:
            heart_diagnosis = 'The person does not have any heart disease'
        
    # Displaying the resul
    st.success(heart_diagnosis)
    
    # Parkinson's Prediction Page [1, 3]
if (selected == "Parkinsons Prediction"):
    
    # Page title
    st.title("Parkinson's Prediction using ML")
    
    # Creating five columns for input fields to handle numerous features 
    col1, col2, col3, col4, col5 = st.columns(5)  
    
    with col1:
        fo = st.text_input('MDVP:Fo(Hz)')
    with col2:
        fhi = st.text_input('MDVP:Fhi(Hz)')
    with col3:
        flo = st.text_input('MDVP:Flo(Hz)')
    with col4:
        Jitter_percent = st.text_input('MDVP:Jitter(%)')
    with col5:
        Jitter_Abs = st.text_input('MDVP:Jitter(Abs)')
        
    with col1:
        RAP = st.text_input('MDVP:RAP')
    with col2:
        PPQ = st.text_input('MDVP:PPQ')
    with col3:
        DDP = st.text_input('Jitter:DDP')
    with col4:
        Shimmer = st.text_input('MDVP:Shimmer')
    with col5:
        Shimmer_dB = st.text_input('MDVP:Shimmer(dB)')
        
    with col1:
        APQ3 = st.text_input('Shimmer:APQ3')
    with col2:
        APQ5 = st.text_input('Shimmer:APQ5')
    with col3:
        APQ = st.text_input('MDVP:APQ')
    with col4:
        DDA = st.text_input('Shimmer:DDA')
    with col5:
        NHR = st.text_input('NHR')
        
    with col1:
        HNR = st.text_input('HNR')
    with col2:
        RPDE = st.text_input('RPDE')
    with col3:
        DFA = st.text_input('DFA')
    with col4:
        spread1 = st.text_input('spread1')
    with col5:
        spread2 = st.text_input('spread2')
        
    with col1:
        D2 = st.text_input('D2')
    with col2:
        PPE = st.text_input('PPE')
        
    # Variable for storing the prediction result
    parkinsons_diagnosis = ''
    
    # Button for Prediction 
    if st.button("Parkinson's Test Result"):
        # Predict the result by passing the features in the correct order
        # All inputs must be nested within double square brackets for the model
        parkinsons_prediction = parkinsons_model.predict([[fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5, APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]])                          
        
        if (parkinsons_prediction == 1):
            parkinsons_diagnosis = "The person has Parkinson's disease"
        else:
            parkinsons_diagnosis = "The person does not have Parkinson's disease"
        
    # Display the final result 
    st.success(parkinsons_diagnosis)