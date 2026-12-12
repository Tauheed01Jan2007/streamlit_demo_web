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
classdata = st.selectbox("Enter Your Class: ", (6, 7, 8, 9, 10, 11, 12))
button = st.button("Done")

if button:
    st.markdown(f"""
        Name: {name}\n
        Father name: {fname}\n
        Address: {adr}\n
        Class: {classdata}
    """)
