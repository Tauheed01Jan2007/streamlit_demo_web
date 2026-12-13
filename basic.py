import sqlite3
import pandas as pd
import streamlit as st             

# st.title("Welcome to Tauheed Khan")
# st.header("Python")
# st.subheader("Java")
# st.markdown("My favorite language Python")
# st.code("""
#         for i in range(1, 5, 1):
#             print("Hello")
#         """)

# 1. Connect to SQLite database (creates 'students.db' automatically)
conn = sqlite3.connect("students.db")
c = conn.cursor()

# 2. Create the table if it doesn't already exist
c.execute("""
    CREATE TABLE IF NOT EXISTS students (
        Eid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        father_name TEXT,
        address TEXT,
        course TEXT,
        year TEXT,
        branch TEXT
    )
""")
conn.commit()

# --- Your Streamlit UI ---
st.title("Student Registration Form")

Eid = st.text_input("Enter Enrollment No:")
name = st.text_input("Enter Your Name:")
fname = st.text_input("Enter Your Father Name:")
adr = st.text_area("Enter Your Address:")
course = st.selectbox("Select Course:", ("Diploma", "B.Tech", "M.Tech"))
year = st.selectbox("Select Year:", ("1st", "2nd", "3rd", "4th"))
branch = st.selectbox(
    "Select Branch:",
    (
        "CSE",
        "CSE(AI&ML)",
        "CSE Data Science",
        "IT",
        "ECE",
        "CSE-Robotics",
        "CSE-DS&ML",
        "CS",
        "CSE-Drone Technology",
        "CSE-Cyber Security",
    ),
)

button = st.button("Done")

if button:
    if name.strip() == "" or fname.strip() == "":
        st.warning("Please enter both your Name and Father's Name.")
    else:
        # 3. Insert the form data into the database
        c.execute(
            """
            INSERT INTO students (name, father_name, address, course, year, branch)
            VALUES (?, ?, ?, ?, ?, ?)
        """,
            (name, fname, adr, course, year, branch),
        )
        conn.commit()

        st.success("Data saved to database successfully!")
        st.markdown(f"""
        **Enrollment No:**{Eid}
        **Name:** {name}  
        **Father name:** {fname}  
        **Address:** {adr}  
        **Course & year:** {course} & {year} year  
        **Branch:** {branch}
        """)

st.sidebar.header("Admin Panel")
admin_pass = st.sidebar.text_input("Enter Admin Password", type="password")

# पासवर्ड यहाँ बदल सकते हैं (अभी 'admin123' सेट है)
if admin_pass == st.secrets["ADMIN_PASSWORD"]:
    st.sidebar.success("Admin Logged In")
    if st.sidebar.checkbox("Show Saved Records"):
        st.subheader("Saved Student Records")
        df = pd.read_sql_query("SELECT * FROM students", conn)
        st.dataframe(df)
elif admin_pass != "":
    st.sidebar.error("Wrong Password!")

conn.close()

