import streamlit as st
import pickle 
pipe=pickle.load(open('pipe.pkl','rb'))
df=pickle.load(open('df.pkl','rb'))
st.title('laptop Price predictor')
import numpy as np 

#Brand
company=st.selectbox('Brand',df['Company'].unique())

# Type of laptop
laptop_type = st.selectbox('Type', df['TypeName'].unique())

#Ram
Ram=st.selectbox('Ram(in GB)',[2,4,6,8,12,24,32,16])

#Weight
Weight=st.number_input('Weight of the laptop')

#TouchScreen
Touchscreen=st.selectbox('Touchscreen',['No','Yes'])

#IPS
ips=st.selectbox('ips',['Yes','No'])

#Screensize
Screensize=st.number_input('Sceen size')

#Resolution

Resolution=st.selectbox('Resolution',['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

#CPU
CPU=st.selectbox('CPU',df['Cpu Brand'].unique())

#hdd
hdd=st.selectbox('HDD(in GB)',[0,128,256,512,1024,2048])

#SSD
SSD=st.selectbox('SSD(in GB)',[0,8,128,256,512,1024])

#GPU
GPU=st.selectbox('GPU',df['Gpu Brand'].unique())

#os
OS=st.selectbox('Os',df['Os'].unique())

if st.button('Predict Price'):
    
    
   
    # query
    ppi= None
    if Touchscreen == 'Yes':
        Touchscreen = 1
    else:
        Touchscreen = 0

    if ips == 'Yes':
        ips = 1
    else:
        ips = 0


    X_res = int(Resolution.split('x')[0])
    Y_res = int(Resolution.split('x')[1])
    if Screensize != 0:
        ppi = ((X_res**2) + (Y_res**2))**0.5 / Screensize
    else:
        ppi = 0
    query = np.array([company,laptop_type,Ram,Weight,Touchscreen,ips,ppi,CPU,hdd,SSD,GPU,OS]) 

    query = query.reshape(1,12)
    st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))

