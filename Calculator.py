import streamlit as st  
import time         

st.title("Sample Calculator")
st.write("This is a simple calculator built with Streamlit.")

a = st.number_input("Enter First No.:", value=None, width= 500)
b = st.number_input("Enter Second No.:", value=None, width= 500)

oper = st.text_input("Enter Operator: ",value=None, width= 500)


if oper == "+":
    result = a + b
elif oper == "-":
    result = a - b
elif oper == "*":
    result = a * b
elif oper == "/":
    #if a==0 or b==0:
    #   st.error("Can not divide by zero", width=500)
    #else:
    #    result = a / b
    try:
        result = a/b
    except ZeroDivisionError:
        st.error("Can not divide by zero", width=500)
elif oper == "**":
    result = a ** b
elif oper == "//":
    if a==0 or b==0:
        st.error("Can not divide by zero", width=500)
    else:
        result = a // b
  
button = st.button("Calculate Now")

if button:
    if a and b:
        with st.spinner("Calculating..."):
            time.sleep(2)
            if not oper:
                st.error("Operator is Empty", width= 500)
            elif oper=="]" or oper=="[" or oper=="?" or oper==">" or oper=="<" or oper=="&"or oper=="^" or oper=="%" or oper=="$" or oper=="#" or oper=="@" or oper=="!" or oper=="~" or oper==")" or oper=="(" or oper=="_" or oper=="=" or oper=="." or oper=="," or oper=="{" or oper=="}" or oper=="|" or oper=="\\" or oper=="`":
                st.error("Invalid operator please select operator (+, -, *, /, **, //)...", width= 500)
            else:
                st.write("Result: ",result)
                
    elif a !=0 and b!=0:
         st.warning("Please fill the input box..", width= 500)
        
