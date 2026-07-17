import streamlit as st
from pathlib import Path
import os

st.set_page_config(page_title="CRUD File Handling", page_icon="📁")

BASE_DIR = Path(".")  # Current folder

st.title("📁 CRUD File Handling")

# Function to list files
def list_files():
    files = [f for f in BASE_DIR.iterdir() if f.is_file()]
    return files

# Sidebar Menu
menu = st.sidebar.radio(
    "Choose Operation",
    ["Browse", "Create", "Read", "Update", "Delete"]
)

# ---------------- Browse ----------------
if menu == "Browse":
    st.header("Browse Files")

    files = list_files()

    if files:
        for f in files:
            st.write("📄", f.name)
    else:
        st.info("No files found.")

# ---------------- Create ----------------
elif menu == "Create":

    st.header("Create File")

    filename = st.text_input("Enter File Name")
    content = st.text_area("Enter Content")

    if st.button("Create File"):

        if filename == "":
            st.warning("Please enter a file name.")

        else:
            p = Path(filename)

            if p.exists():
                st.error("File already exists.")

            else:
                p.write_text(content, encoding="utf-8")
                st.success("File Created Successfully")

# ---------------- Read ----------------
elif menu == "Read":

    st.header("Read File")

    filename = st.text_input("Enter File Name")

    if st.button("Read File"):

        p = Path(filename)

        if p.exists() and p.is_file():

            data = p.read_text(encoding="utf-8")

            st.success("File Read Successfully")

            st.text_area("Content", data, height=250)

        else:
            st.error("File does not exist.")

# ---------------- Update ----------------
elif menu == "Update":

    st.header("Update File")

    filename = st.text_input("Enter File Name")

    option = st.radio(
        "Choose Update Operation",
        ["Rename File", "Replace Content", "Append Content"]
    )

    if option == "Rename File":

        new_name = st.text_input("New File Name")

        if st.button("Rename"):

            p = Path(filename)

            if p.exists():

                p.rename(new_name)

                st.success("File Renamed Successfully")

            else:

                st.error("File not found.")

    elif option == "Replace Content":

        new_content = st.text_area("New Content")

        if st.button("Replace"):

            p = Path(filename)

            if p.exists():

                p.write_text(new_content, encoding="utf-8")

                st.success("Content Replaced Successfully")

            else:

                st.error("File not found.")

    elif option == "Append Content":

        append_data = st.text_area("Content to Append")

        if st.button("Append"):

            p = Path(filename)

            if p.exists():

                with open(p, "a", encoding="utf-8") as f:
                    f.write(" " + append_data)

                st.success("Content Added Successfully")

            else:

                st.error("File not found.")

# ---------------- Delete ----------------
elif menu == "Delete":

    st.header("Delete File")

    filename = st.text_input("Enter File Name")

    if st.button("Delete File"):

        p = Path(filename)

        if p.exists():

            os.remove(p)

            st.success("File Deleted Successfully")

        else:

            st.error("File does not exist.")