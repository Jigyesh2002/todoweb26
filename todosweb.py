import streamlit as st
import functions
st.title("Todo Web")
st.subheader("Todo Web Application")
st.write("This app is made to maintain your daily todos!")
todos = functions.read_todos()
def add_todo():
    todo1 = st.session_state["new_todo"] + "\n"
    todos.append(todo1)
    functions.write_todos(todos)
    st.session_state["new_todo"] = ""
for index,todo in enumerate(todos):
    checkBox = st.checkbox(todo,key=todo)
    if checkBox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()
st.text_input(label="Enter a todo",placeholder="Todo",on_change=add_todo,key="new_todo")
# st.session_state