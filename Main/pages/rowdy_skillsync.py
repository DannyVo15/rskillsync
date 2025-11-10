#pages/rowdy_skillsync.py
import  streamlit as st

#update the filenames differ 
LOGIN_ENTRY = "welcome-age.py"      #the main app file that shows the login 
WELCOME_PAGE = "pages/WelcomePage.py"   #the welcome page file 

#not logged in? rember destination, then go to login 
if "user" not in st.session_state:
    st.session_state["return_to"] = WELCOME_PAGE
    st.switch_page(LOGIN_ENTRY)
else:
    #Already logged in -> go straight to Welcome page
    st.switch_page(WELCOME_PAGE)