import streamlit as st

st.title('Hello Geek, Welcome to the Game')
st.header("ready for ml action")
st.subheader("Greatest coder")
st.text("play the game")
st.markdown("HI")
st.markdown("# Hi")
st.markdown("## Hi")
st.success('Data is submitted')
st.error('Unidentified data')
st.warning('EDGE VARIABLE')
st.info('information')

exp = ZeroDivisionError('Division not poissible with zero')

st.exception(exp)

st.write(1+2+3)
st.write('1+2+3')
st.checkbox('male')
st.code('x =10\n'
        'for i in range(10)\n'
            '   print(i)' )

if st.checkbox('Male'):
    st.write('Youre an adult')

radioButton = st.radio('Select :',('Male','female','other'))

if radioButton == 'Male':
    st.write('Youre a male')
elif radioButton == 'female':
    st.write('Yoyre a female')
else:
    st.write('Youre a other')


selectBox = st.selectbox('DataScience :', ['Data Analysis','Machine L', 'scraping'])
st.write('Yoy have selected', selectBox)

if st.button('click me'):
    st.write('Thanks for clicking me')
vol = st.slider('Select the volume',1,100,1)
st.write('Volume is :' ,vol)
st.subheader("Text Input")
username = st.text_input("Enter Username")
Password = st.text_input("Enter Password" , type = "password")
st.subheader("Text area")
st.text_area('Write about yourself')
st.number_input('Enter age',18,110)
st.time_input('Enter Time')
st.date_input('Enter Date')
