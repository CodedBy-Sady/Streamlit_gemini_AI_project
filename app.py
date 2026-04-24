import streamlit as st 
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image


st.title("Note Summry and quiz generator")

st.markdown("upload 3 images to generate note summary and quizes")

st.divider()

with st.sidebar:
    st.header("Controls")
    
    # Images part
    
    images=st.file_uploader("Upload the photo of your note",
                    type=['jpg', 'jpeg', 'png'],
                    accept_multiple_files=True
                    )
    pil_image=[]
    
    for img in images:
        pil_img = Image.open(img)
        pil_image.append(pil_img )
        
    if images:
        if len(images) > 3:
            st.error("upload max 3 image")
        else:
            st.subheader("your uploaded images")
            
            col= st.columns(len(images))
            
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
                
    
    # Difficulty choose part
    
    selected_option = st.selectbox(
        "Enter difficulty for your quiz",
        ("Easy", "Medium", "Hard"),
        index= None
        
    )
    
    if selected_option:
        st.markdown(f"quiz difficulty is set to **{selected_option}**")
        
    pressed=st.button("Click the button to initate ai", type="primary")


if pressed:
    if not images:
        st.error("You must upload at least 1 image to generate the quiz")
    
    if not selected_option:
        st.error("You must select difficulty level to generate the quiz")
        
    
    if images and selected_option:
        
        #note part
        with st.container(border=True):
            st.subheader("Your note")
            
            #the portion below will be replaced by api call
            
            with st.spinner("Ai is writing note for you"):
                generated_notes = note_generator(pil_image)
                st.markdown(generated_notes)
            
            
        
        #Audio transcript part
        
        with st.container(border=True):
            st.subheader("Audio transcription")
            
            # api call
            with st.spinner("ai audio is loading"):
                
                #cleaning markdown
                
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")
                
                
                audio_transcript= audio_transcription(generated_notes)
                st.audio(audio_transcript)
            
            
        #quiz part
        
        
        with st.container(border=True):
            
            with st.spinner("quiz question is almost ready"):
                st.subheader(f"Quiz {selected_option} Difficulty")
                quiz = quiz_generator(pil_image,selected_option)
                st.markdown(quiz)
    
