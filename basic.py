import streamlit as st              

# st.title("Welcome to Tauheed Khan")
# st.header("Python")
# st.subheader("Java")
# st.markdown("My favorite language Python")
# st.code("""
#         for i in range(1, 5, 1):
#             print("Hello")
#         """)
name = st.text_input("Enter Your Name: ")
fname = st.text_input("Enter Your Father Name: ")
adr = st.text_area("Enter Your Address: ")
course = st.selectbox("Enter Coures: ", ("Diploma", "B.Tech", "M.Tech"))
year = st.selectbox("Select Year: ", ("1st", "2nd", "3rd", "4th"))
branch = st.selectbox("Select Branch: ", ("CSE", "CSE(AI&ML)", "CSE Data Science", "IT", "ECE", "CSE-Robotics", "CSE-DS&ML", "CS"))
button = st.button("Done")

if button:
    st.markdown(f"""
        Name: {name}\n
        Father name: {fname}\n
        Address: {adr}\n
        Course & year: {course} & {year} year\n
        Branch: {branch}
    """)
