import streamlit as st

st.set_page_config(
    page_title="Library Management System",
    page_icon="📚",
    layout="wide"
)

if "books" not in st.session_state:
    st.session_state.books = []

if "issued" not in st.session_state:
    st.session_state.issued = []

st.title("📚 Library Management System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Home",
        "Add Book",
        "View Books",
        "Search Book",
        "Issue Book",
        "Return Book",
        "Issued Books"
    ]
)

if menu == "Home":
    st.header("Welcome to Library Management System")
    st.write("This website helps to manage books, students, issue and return records.")

elif menu == "Add Book":
    st.header("Add New Book")

    book_id = st.text_input("Book ID")
    title = st.text_input("Book Title")
    author = st.text_input("Author")
    quantity = st.number_input("Quantity", min_value=1, step=1)

    if st.button("Add Book"):
        if book_id and title and author:
            book = {
                "Book ID": book_id,
                "Title": title,
                "Author": author,
                "Quantity": quantity
            }
            st.session_state.books.append(book)
            st.success("Book added successfully!")
        else:
            st.warning("Please fill all book details.")

elif menu == "View Books":
    st.header("Available Books")

    if st.session_state.books:
        st.table(st.session_state.books)
    else:
        st.warning("No books available.")

elif menu == "Search Book":
    st.header("Search Book")

    search = st.text_input("Enter book title")

    if st.button("Search"):
        found = [
            book for book in st.session_state.books
            if search.lower() in book["Title"].lower()
        ]

        if found:
            st.table(found)
        else:
            st.error("Book not found.")

elif menu == "Issue Book":
    st.header("Issue Book")

    student_name = st.text_input("Student Name")
    book_title = st.text_input("Book Title to Issue")

    if st.button("Issue Book"):
        if student_name and book_title:
            for book in st.session_state.books:
                if book["Title"].lower() == book_title.lower() and book["Quantity"] > 0:
                    book["Quantity"] -= 1

                    st.session_state.issued.append({
                        "Student Name": student_name,
                        "Book Issued": book_title
                    })

                    st.success("Book issued successfully!")
                    break
            else:
                st.error("Book not available.")
        else:
            st.warning("Please enter student name and book title.")

elif menu == "Return Book":
    st.header("Return Book")

    student_name = st.text_input("Student Name")
    book_title = st.text_input("Book Title to Return")

    if st.button("Return Book"):
        if student_name and book_title:
            for record in st.session_state.issued:
                if (
                    record["Student Name"].lower() == student_name.lower()
                    and record["Book Issued"].lower() == book_title.lower()
                ):
                    st.session_state.issued.remove(record)

                    for book in st.session_state.books:
                        if book["Title"].lower() == book_title.lower():
                            book["Quantity"] += 1

                    st.success("Book returned successfully!")
                    break
            else:
                st.error("No issue record found.")
        else:
            st.warning("Please enter student name and book title.")

elif menu == "Issued Books":
    st.header("Issued Books Records")

    if st.session_state.issued:
        st.table(st.session_state.issued)
    else:
        st.warning("No books have been issued yet.")