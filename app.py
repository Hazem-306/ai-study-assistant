# 1. Importing extensions 
import streamlit as st 
import google.generativeai as ai

# 2. Creating app title
st.title('AI Studying Assistant✨')

# 3. Making app tabs
questions_tab, quizzes_tab, planner_tab = st.tabs(
    ['Q&A ⁉️', 'Quizzes📃', 'Study Planner✅'])

# 4. Building the questions tab
with questions_tab:
    col1, col2 = st.columns(2)
    
    # Building column 1
    with col1:
        subject = st.selectbox(label='Choose a subject:',
            options=['Math', 'Programming', 'Physics', 'AI'])
        tone = st.selectbox(label='choose a tone:', 
            options=['Friendly', 'Professional'])
    
    # Building column 2
    with col2:
        details = st.selectbox(label='Choose level of details:',
            options=['Brief', 'Medium', 'Detailed'])
        edu_level = st.selectbox(label='Choose educational level:', 
            options=['School', 'University', 'Graduated'])
    
    st.divider()
    
    # Adding the chatting widget 
    question = st.chat_input('Enter your question:')
    
    # If the question is asked
    if question:
        # 1st chatting message
        with st.chat_message('human', avatar='😉'):
            st.write(question)
        
        # Gemini setup   
        gemini = 'gemini-3.1-flash-lite-preview'
        
        ai.configure(api_key=st.secrets['gemini_api'])
        model = ai.GenerativeModel(model_name=gemini)
        
        # 2nd chatting message 
        with st.chat_message('ai', avatar='🤖'):
            prompt = f'''
            You are an expert AI Studying assistant
            that will answer me this question in {subject}: 
            {question}

            Customize your answer using this info:
            I am with {edu_level} education level and
            I need a {details} level of details with 
            explaining it in {tone} tone. 
            
            In case of the level of details is brief, 
            answer within 30 words
            '''
            with st.spinner('Generating...🧠'):
                answer = model.generate_content(prompt)
            st.write(answer.text)
            
with quizzes_tab:
    st.title('Coming soon!')    

with planner_tab:
    st.title('Coming soon!')        