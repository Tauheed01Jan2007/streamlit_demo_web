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
message = st.text_area("Enter Your Message: ")
button = st.button("Done")

if button:
    st.markdown(f"""
        Name: {name}\n
        Father name: {fname}\n
        Message: {message}
    """)