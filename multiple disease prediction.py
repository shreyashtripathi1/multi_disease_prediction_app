# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 16:22:06 2026

@author: tripa
"""

import numpy as np
import pickle
import streamlit as st
from streamlit_option_menu import option_menu


diabetes_model = pickle.load(open('diabetes.sav','rb'))
breast_model = pickle.load(open('breastCancer.sav','rb'))
heart_model = pickle.load(open('heart.sav','rb'))

with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Breast Cancer Detection'],
                           
                           icons = ['clipboard2-pulse','heart','record-circle'],
                           
                           default_index = 0)
    
if (selected=='Diabetes Prediction'):
    st.title('Diabetes Prediction using ML')
    
    col1, col2 , col3 = st.columns(3)
    with col1:
        Pregnancies = st.number_input('Number of Pregnencies')
    with col2:
        Glucose = st.number_input('Glocose Level')
    with col3:
        BloodPressure = st.number_input('Blood Pressure value')
    with col1:
        SkinThickness = st.number_input('Skin Thickness value')
    with col2:
        Insulin = st.number_input('Insulin value')
    with col3:
        BMI = st.number_input('BMI value')
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function value')
    with col2:
        Age = st.number_input('Age of Person')
    
    diab_diagnosis=''
    if st.button('Diabetes Test Result'):
        diab_prediction = diabetes_model.predict([[Pregnancies , Glucose ,BloodPressure, SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]])
        if(diab_prediction[0]==1):
            diab_diagnosis = 'The person is Diabetic'
        else:
            diab_diagnosis = 'The person is not Diabetic'
    st.success(diab_diagnosis)
    
    
if(selected=='Heart Disease Prediction'):
    st.title('Heart Disease Prediction using ML')
    
    #age	sex	cp	trestbps	chol	fbs	restecg	thalach	exang	oldpeak	slope	ca	thal	target
    
    col1, col2 , col3 = st.columns(3)
    with col1:
        age = st.number_input('Age of person')
    with col2:
        sex = st.number_input('Gender of person')
    with col3:
        cp = st.number_input('Chest pain type')
    with col1:
        trestbps = st.number_input('Resting blood pressure')
    with col2:
        chol = st.number_input('cholestoral value')
    with col3:
        fbs = st.number_input('fasting blood sugar value')
    with col1:
        restecg = st.number_input('resting electrocardiographic results')
    with col2:
        thalach = st.number_input('maximum heart rate achived')
    with col3:
        exang = st.number_input('exercise induced angina')
    with col1:
        oldpeak = st.number_input('ST depression induced by exercise relative to rest')
    with col2:
        slope = st.number_input('the slope of the peak exercise ST segment')
    with col3:
        ca = st.number_input('number of major vessels (0-3) colored by flourosopy')
    with col1:
        thal = st.number_input('Thal value')
    
    heart_diagnosis=''
    if st.button('Heart Disease Test Result'):
        heart_prediction = heart_model.predict([[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
        if(heart_prediction[0]==1):
            heart_diagnosis = 'The person has a heart disease'
        else:
            heart_diagnosis = 'The person does not have a heart dsease'
    st.success(heart_diagnosis)
    
    
if(selected=='Breast Cancer Detection'):
    st.title('Breast Cancer Detection using ML') 
    
    col1, col2 , col3 = st.columns(3)
    with col1:
        r = st.number_input('radius of breast')
    with col2:
        t = st.number_input('texture of breast')
    with col3:
        p = st.number_input('perimeter of breast')
    with col1:
        a = st.number_input('area of breast')
    with col2:
        s = st.number_input('smoothness of breast')
    with col3:
        cm = st.number_input('compactness of breast')
    with col1:
        cv = st.number_input('concativity of breast')
    with col2:
        cvp = st.number_input('concave points of breast')
    with col3:
        sy = st.number_input('symmetry of breast')
    with col1:
        fd = st.number_input('fractal dimention of breast')
    with col2:
        re = st.number_input('radius error')
    with col3:
        te = st.number_input('texture error')
    with col1:
        pe = st.number_input('perimeter error')
    with col2:
        ae = st.number_input('area error')
    with col3:
        se = st.number_input('smoothness error')
    with col1:
        cme = st.number_input('compactness error')
    with col2:
        cve = st.number_input('concativity error')
    with col3:
        cvpe = st.number_input('concave points error')
    with col1:
        sye = st.number_input('symmetric error')
    with col2:
        fde = st.number_input('fractal dimention error')
    with col3:
        wr = st.number_input('worst radius')
    with col1:
        wt = st.number_input('worst texture')
    with col2:
        wp = st.number_input('worst perimeter')
    with col3:
        wa = st.number_input('worst area')
    with col1:
        ws = st.number_input('worst smoothness')
    with col2:
        wcm = st.number_input('worst compactness')
    with col3:
        wcv = st.number_input('worst concavativity')
    with col1:
        wcvp = st.number_input('worst concave points')
    with col2:
        wsy = st.number_input('worst symmetry')
    with col3:
        wfd = st.number_input('worst fractal dimention')
    
    breast_diagnosis=''
    if st.button('Breast Cancer Test Result'):
        breast_prediction = breast_model.predict([[r,t,p,a,s,cm,cv,cvp,sy,fd,re,te,pe,ae,se,cme,cve,cvpe,sye,fde,wr,wt,wp,wa,ws,wcm,wcv,wcvp,wsy,wfd]])
        if(breast_prediction[0]==1):
            breast_diagnosis = 'The person has breast cancer'
        else:
            breast_diagnosis = 'The person does not have breast cancer'
    st.success(breast_diagnosis)