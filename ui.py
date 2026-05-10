import streamlit as st
import requests
if "http_session" not in st.session_state:
    st.session_state.http_session = requests.Session()

http_session = st.session_state.http_session
from theme.style import get_theme, apply_theme



# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────

BASE_URL = "http://127.0.0.1:5001"

st.set_page_config(page_title="Employee Management System", layout="wide",initial_sidebar_state="expanded")

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if "page" not in st.session_state:
    st.session_state.page = "Login"

theme = get_theme(st.session_state.theme)
st.markdown(apply_theme(theme), unsafe_allow_html=True)


# ─────────────────────────────────────────────
# API SERVICES
# ─────────────────────────────────────────────

def login_user(data):
    return http_session.post(f"{BASE_URL}/Authentication%20APIs/login", json=data)

def get_all_employees():
    return http_session.get(f"{BASE_URL}/Employee%20APIs/get_allemp")

def get_all_departments():
    return http_session.get(f"{BASE_URL}/Department%20APIs/get_dep")

def get_today_all_attendance():
    return http_session.get(f"{BASE_URL}/Attendance%20APIs/today/all")

def get_all_employees():
    return http_session.get(f"{BASE_URL}/Employee%20APIs/get_allemp")

def get_employee(emp_id):
    return http_session.get(f"{BASE_URL}/Employee%20APIs/get_emp/{emp_id}")

def add_employee(data):
    return http_session.post(f"{BASE_URL}/Employee%20APIs/add_emp", json=data)

def update_employee(emp_id, data):
    return http_session.put(f"{BASE_URL}/Employee%20APIs/update_emp/{emp_id}", json=data)

def delete_employee(emp_id):
    return http_session.delete(f"{BASE_URL}/Employee%20APIs/del_emp/{emp_id}")

def get_employees_by_department(dep_id):
    return http_session.get(f"{BASE_URL}/Employee%20APIs/get_empbydep_id/{dep_id}")

def get_employees_by_salary(min_salary, max_salary):
    return http_session.get(f"{BASE_URL}/Employee%20APIs/get_emp_by_salary?min={min_salary}&max={max_salary}")

def add_department(data):
    return http_session.post(f"{BASE_URL}/Department%20APIs/add_dep", json=data)

def delete_department(dep_id):
    return http_session.delete(f"{BASE_URL}/Department%20APIs/del_dep/{dep_id}")

def get_department_by_id(dep_id):
    return http_session.get(f"{BASE_URL}/Department%20APIs/get_dep_by_id/{dep_id}")

def update_department(dep_id, data):
    return http_session.put(f"{BASE_URL}/Department%20APIs/update_dep/{dep_id}", json=data)

def checkin(data):
    return http_session.post(f"{BASE_URL}/Attendance%20APIs/checkIN", json=data)

def checkout(data):
    return http_session.put(f"{BASE_URL}/Attendance%20APIs/CheckOUT", json=data)

def get_today_attendance(employee_id):
    return http_session.get(f"{BASE_URL}/Attendance%20APIs/today/attendance/{employee_id}")

def get_attendance_history(employee_id):
    return http_session.get(f"{BASE_URL}/Attendance%20APIs/get_attendance_history/{employee_id}")

def get_attendance_by_date_range(employee_id, start_date, end_date):
    return http_session.get(
        f"{BASE_URL}/Attendance%20APIs/get_attendance_by_date_range/{employee_id}",
        params={"start_date": start_date, "end_date": end_date}
    )


# ─────────────────────────────────────────────
# PAGES
# ─────────────────────────────────────────────

def show_login():
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("""
            <div style='text-align: center; padding: 20px 0px 10px 0px;'>
                <h1> Welcome Back</h1>
                <p style='opacity: 0.6;'>Login to Employee Management System</p>
            </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit = st.form_submit_button("Login", use_container_width=True)

        if submit:
            if not username or not password:
                st.error("Enter username and password")
            else:
                data = {"username": username, "password": password}
                response = login_user(data)

                try:
                    res = response.json()
                    if res["status"] == "success":
                        st.session_state.page = "Dashboard"
                        st.session_state.user = username
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error(res["msg"])

                except Exception:
                    st.error("Login failed")
                    st.text(response.text)


def show_dashboard():
    st.title("Dashboard")

    from datetime import date
    today = date.today().strftime("%A, %B %d, %Y")
    st.markdown(f"Welcome back, **{st.session_state.user}**!")
    st.markdown(f"Today is {today}")
    st.divider()

    emp_response = get_all_employees()
    dep_response = get_all_departments()
    att_response = get_today_all_attendance()

    try:
        emp_data = emp_response.json()
        dep_data = dep_response.json()
        att_data = att_response.json()

        total_employees = emp_data["data"]["total"]
        total_departments = len(dep_data["data"])
        checked_in = att_data["data"]["checked_in"]
        checked_out = att_data["data"]["checked_out"]
        absent = att_data["data"]["absent"]

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Employees", total_employees)
        with col2:
            st.metric("Total Departments", total_departments)
        with col3:
            st.metric("Checked In Today", checked_in)
        with col4:
            st.metric("Absent Today", absent)

        st.divider()

        import plotly.graph_objects as go

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            st.markdown("### Today's Attendance")
            fig = go.Figure(data=[go.Pie(
                labels=["Checked In", "Checked Out", "Absent"],
                values=[checked_in, checked_out, absent],
                hole=0.4
            )])
            fig.update_layout(showlegend=True, height=400,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True, key="att_pie_chart")

        with chart_col2:
            st.markdown("### Department wise Employees")
            dep_data_list = dep_data["data"]
            dep_names = []
            dep_counts = []

            for dep in dep_data_list:
                emp_res = get_employees_by_department(dep["id"])
                emp_res_data = emp_res.json()
                if emp_res_data["status"] == "success":
                    dep_names.append(dep["name"])
                    dep_counts.append(emp_res_data["data"]["total"])
                else:
                    dep_names.append(dep["name"])
                    dep_counts.append(0)

            fig2 = go.Figure(data=[go.Pie(
                labels=dep_names,
                values=dep_counts,
                hole=0.4,
                marker=dict(colors=["#6C63FF", "#00C49F", "#FF6B6B", "#FFB347", "#4FC3F7"])
            )])
            fig2.update_layout(
                showlegend=True,
                height=400,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig2, use_container_width=True, key="department_chart")

    except Exception as e:
        st.error(f"Failed to load dashboard: {e}")


def show_employee():
    st.title("Employee")

    # ── Option D — Action Cards ──
    if "emp_action" not in st.session_state:
        st.session_state.emp_action = "All Employees"

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
      if st.button("All Employees", use_container_width=True, key="emp_all"):
        st.session_state.emp_action = "All Employees"
    with col2:
      if st.button("Add Employee", use_container_width=True, key="emp_add"):
        st.session_state.emp_action = "Add Employee"
    with col3:
      if st.button("Search", use_container_width=True, key="emp_search"):
        st.session_state.emp_action = "Search"
    with col4:
      if st.button("Update", use_container_width=True, key="emp_update"):
        st.session_state.emp_action = "Update"
    with col5:
      if st.button("Delete", use_container_width=True, key="emp_delete"):
        st.session_state.emp_action = "Delete"
    st.divider()

    # ────────────────────────────────
    # All Employees
    # ────────────────────────────────
    if st.session_state.emp_action == "All Employees":
        st.subheader("All Employees")

        response = get_all_employees()

        try:
            data = response.json()
            employees = data["data"]["data"]

            if not employees:
                st.info("No employees found")
            else:
                st.dataframe(employees, use_container_width=True)

        except Exception as e:
            st.error(f"Failed to load employees: {e}")

    # ────────────────────────────────
    # Add Employee
    # ────────────────────────────────
    elif st.session_state.emp_action == "Add Employee":
        st.subheader("Add New Employee")

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with st.form("add_employee_form"):
                name = st.text_input("Name", placeholder="Enter name")
                email = st.text_input("Email", placeholder="Enter email")
                salary = st.text_input("Salary", placeholder="Enter salary")

                dep_response = get_all_departments()
                dep_data = dep_response.json()
                departments = dep_data["data"]
                dep_options = {dep["name"]: dep["id"] for dep in departments}
                selected_dep = st.selectbox("Department", list(dep_options.keys()))
                department_id = dep_options[selected_dep]

                submit = st.form_submit_button("Add Employee", use_container_width=True)

            if submit:
                if not name or not email or not salary:
                    st.error("Fill all fields")
                else:
                    data = {
                        "name": name,
                        "email": email,
                        "salary": salary,
                        "department_id": int(department_id)
                    }
                    response = add_employee(data)
                    result = response.json()
                    if result["status"] == "success":
                        st.success("Employee added successfully!")
                    else:
                        st.error(result["msg"])

    # ────────────────────────────────
    # Search
    # ────────────────────────────────
    elif st.session_state.emp_action == "Search":
        st.subheader("Search Employees")

        search_type = st.selectbox(
            "Search By",
            ["Employee ID", "Department", "Salary Range"]
        )

        if search_type == "Employee ID":
            emp_response = get_all_employees()
            emp_data = emp_response.json()
            employees_list = emp_data["data"]["data"]
            emp_options = {str(emp['id']): emp["id"] for emp in employees_list}
            selected_emp = st.selectbox("Select Employee", list(emp_options.keys()))
            emp_id = emp_options[selected_emp]

            if st.button("Search"):
                response = get_employee(emp_id)
                result = response.json()
                if result["status"] == "success":
                    emp = result["data"]
                    st.dataframe([emp])
                else:
                    st.error(result["msg"])

        elif search_type == "Department":
            dep_response = get_all_departments()
            dep_data = dep_response.json()
            departments = dep_data["data"]
            dep_options = {dep["name"]: dep["id"] for dep in departments}
            selected_dep = st.selectbox("Department", list(dep_options.keys()))
            dep_id = dep_options[selected_dep]

            if st.button("Search"):
                response = get_employees_by_department(dep_id)
                result = response.json()
                if result["status"] == "success":
                    employees = result["data"]["data"]
                    st.dataframe(employees, use_container_width=True)
                else:
                    st.error(result["msg"])

        elif search_type == "Salary Range":
            col1, col2 = st.columns(2)
            with col1:
                min_sal = st.number_input("Min Salary", min_value=0, step=1000)
            with col2:
                max_sal = st.number_input("Max Salary", min_value=0, step=1000)

            if st.button("Search"):
                response = get_employees_by_salary(min_sal, max_sal)
                result = response.json()
                if result["status"] == "success":
                    employees = result["data"]["data"]
                    st.dataframe(employees, use_container_width=True)
                else:
                    st.error(result["msg"])


    # ── Update ──
    elif st.session_state.emp_action == "Update":
        st.subheader("Update Employee")

        emp_response = get_all_employees()
        emp_data = emp_response.json()
        employees_list = emp_data["data"]["data"]
        emp_options = {str(emp['id']): emp for emp in employees_list}
        selected = st.selectbox("Select Employee", list(emp_options.keys()), key="update_emp_select")
        emp = emp_options[selected]

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with st.form("update_employee_form"):
              new_name = st.text_input("Name", value=emp["name"])
              new_email = st.text_input("Email", value=emp["email"])
              new_salary = st.text_input("Salary", value=emp["salary"])

              dep_response = get_all_departments()
              dep_data = dep_response.json()
              departments = dep_data["data"]
              dep_options = {dep["name"]: dep["id"] for dep in departments}
              current_dep = emp["department_name"]
              selected_dep = st.selectbox(
              "Department",
              list(dep_options.keys()),
              index=list(dep_options.keys()).index(current_dep) if current_dep in dep_options else 0,
              key="update_dep_select")

              update_btn = st.form_submit_button("Update Employee", use_container_width=True)
        if update_btn:
            update_data = {
                "name": new_name,
                "email": new_email,
                "salary": new_salary,
                "department_id": dep_options[selected_dep]
            }
            res = update_employee(emp["id"], update_data)
            result = res.json()
            if result["status"] == "success":
                st.success("Employee updated!")
                st.rerun()
            else:
                st.error(result["msg"])

    # ── Delete ──
    elif st.session_state.emp_action == "Delete":
        st.subheader("Delete Employee")

        emp_response = get_all_employees()
        emp_data = emp_response.json()
        employees_list = emp_data["data"]["data"]
        emp_options = {str(emp['id']): emp["id"] for emp in employees_list}
        selected = st.selectbox("Select Employee", list(emp_options.keys()), key="delete_emp_select")

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
           st.warning(f"Are you sure you want to delete **{selected}**?")
           if st.button("Delete Employee", use_container_width=True):
            res = delete_employee(emp_options[selected])
            result = res.json()
            if result["status"] == "success":
             st.success("Employee deleted!")
             import time
             time.sleep(1)
             st.rerun()
            else:
                st.error(result["msg"])

def show_department():
    st.title("Department")

    if "dep_action" not in st.session_state:
        st.session_state.dep_action = "All Departments"

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        if st.button("All Departments", use_container_width=True, key="dep_all"):
            st.session_state.dep_action = "All Departments"
    with col2:
        if st.button("Add Department", use_container_width=True, key="dep_add"):
            st.session_state.dep_action = "Add Department"
    with col3:
        if st.button("Search", use_container_width=True, key="dep_search"):
            st.session_state.dep_action = "Search"
    with col4:
        if st.button("Update", use_container_width=True, key="dep_update"):
            st.session_state.dep_action = "Update"
    with col5:
        if st.button("Delete", use_container_width=True, key="dep_delete"):
            st.session_state.dep_action = "Delete"

    st.divider()

    # ── All Departments ──
    if st.session_state.dep_action == "All Departments":
        st.subheader("All Departments")
        response = get_all_departments()
        try:
            data = response.json()
            departments = data["data"]
            if not departments:
                st.info("No departments found")
            else:
                st.dataframe(departments, use_container_width=True)
        except Exception as e:
            st.error(f"Failed to load departments: {e}")

    # ── Add Department ──
    elif st.session_state.dep_action == "Add Department":
        st.subheader("Add New Department")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with st.form("add_department_form"):
                dp_name = st.text_input("Department Name", placeholder="Enter department name")
                submit = st.form_submit_button("Add Department", use_container_width=True)

            if submit:
                if not dp_name:
                    st.error("Enter department name")
                else:
                    response = add_department({"dp_name": dp_name})
                    result = response.json()
                    if result["status"] == "success":
                        st.success("Department added successfully!")
                    else:
                        st.error(result["msg"])

    # ── Search ──
    elif st.session_state.dep_action == "Search":
        st.subheader("Search Department")
        dep_response = get_all_departments()
        dep_data = dep_response.json()
        departments = dep_data["data"]
        dep_options = {str(dep["id"]): dep["id"] for dep in departments}
        selected = st.selectbox("Select Department ID", list(dep_options.keys()), key="search_dep_select")

        if st.button("Search"):
            response = get_department_by_id(dep_options[selected])
            result = response.json()
            if result["status"] == "success":
                st.dataframe([result["data"]])
            else:
                st.error(result["msg"])

    # ── Update ──
    elif st.session_state.dep_action == "Update":
        st.subheader("Update Department")
        dep_response = get_all_departments()
        dep_data = dep_response.json()
        departments = dep_data["data"]
        dep_options = {str(dep["id"]): dep for dep in departments}
        selected = st.selectbox("Select Department ID", list(dep_options.keys()), key="update_dep_select2")
        dep = dep_options[selected]

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with st.form("update_department_form"):
                new_name = st.text_input("Department Name", value=dep["name"])
                update_btn = st.form_submit_button("Update Department", use_container_width=True)

            if update_btn:
                if not new_name:
                    st.error("Enter department name")
                else:
                    res = update_department(dep["id"], {"name": new_name})
                    result = res.json()
                    if result["status"] == "success":
                        st.success("Department updated!")
                        st.rerun()
                    else:
                        st.error(result["msg"])

    # ── Delete ──
    elif st.session_state.dep_action == "Delete":
        st.subheader("Delete Department")
        dep_response = get_all_departments()
        dep_data = dep_response.json()
        departments = dep_data["data"]
        dep_options = {str(dep["id"]): dep["id"] for dep in departments}
        selected = st.selectbox("Select Department ID", list(dep_options.keys()), key="delete_dep_select")

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.warning(f"Are you sure you want to delete department ID **{selected}**?")
            if st.button("Delete Department", use_container_width=True):
                res = delete_department(dep_options[selected])
                result = res.json()
                if result["status"] == "success":
                    st.success("Department deleted!")
                    st.rerun()
                else:
                    st.error(result["msg"])


def show_attendance():
    def show_attendance():
     st.title("Attendance")

    if "att_action" not in st.session_state:
        st.session_state.att_action = "Today's Attendance"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("Today's Attendance", use_container_width=True, key="att_today"):
            st.session_state.att_action = "Today's Attendance"
    with col2:
        if st.button("Check In", use_container_width=True, key="att_checkin"):
            st.session_state.att_action = "Check In"
    with col3:
        if st.button("Check Out", use_container_width=True, key="att_checkout"):
            st.session_state.att_action = "Check Out"
    with col4:
        if st.button("History", use_container_width=True, key="att_history"):
            st.session_state.att_action = "History"

    st.divider()

    # ── Today's Attendance ──
    if st.session_state.att_action == "Today's Attendance":
        st.subheader("Today's Attendance")

        emp_response = get_all_employees()
        emp_data = emp_response.json()
        employees_list = emp_data["data"]["data"]
        emp_options = {str(emp['id']): emp["id"] for emp in employees_list}
        selected = st.selectbox("Select Employee ID", list(emp_options.keys()), key="today_emp_select")

        if st.button("Get Attendance"):
            response = get_today_attendance(emp_options[selected])
            result = response.json()
            if result["status"] == "success":
                st.dataframe([result["data"]])
            else:
                st.error(result["msg"])

    # ── Check In ──
    elif st.session_state.att_action == "Check In":
        st.subheader("Check In")

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            emp_response = get_all_employees()
            emp_data = emp_response.json()
            employees_list = emp_data["data"]["data"]
            emp_options = {str(emp['id']): emp["id"] for emp in employees_list}

            with st.form("checkin_form"):
                selected = st.selectbox("Select Employee ID", list(emp_options.keys()), key="checkin_emp_select")
                submit = st.form_submit_button("Check In", use_container_width=True)

            if submit:
                response = checkin({"employee_id": emp_options[selected]})
                result = response.json()
                if result["status"] == "success":
                    st.success("Checked in successfully!")
                    import time
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(result["msg"])

    # ── Check Out ──
    elif st.session_state.att_action == "Check Out":
        st.subheader("Check Out")

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            emp_response = get_all_employees()
            emp_data = emp_response.json()
            employees_list = emp_data["data"]["data"]
            emp_options = {str(emp['id']): emp["id"] for emp in employees_list}

            with st.form("checkout_form"):
                selected = st.selectbox("Select Employee ID", list(emp_options.keys()), key="checkout_emp_select")
                submit = st.form_submit_button("Check Out", use_container_width=True)

            if submit:
                response = checkout({"employee_id": emp_options[selected]})
                result = response.json()
                if result["status"] == "success":
                    st.success("Checked out successfully!")
                    import time
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(result["msg"])

    # ── History ──
    elif st.session_state.att_action == "History":
        st.subheader("Attendance History")

        search_type = st.selectbox(
            "Search By",
            ["Employee History", "Date Range"],
            key="history_search_type"
        )

        emp_response = get_all_employees()
        emp_data = emp_response.json()
        employees_list = emp_data["data"]["data"]
        emp_options = {str(emp['id']): emp["id"] for emp in employees_list}

        if search_type == "Employee History":
            selected = st.selectbox("Select Employee ID", list(emp_options.keys()), key="history_emp_select")

            if st.button("Get History"):
                response = get_attendance_history(emp_options[selected])
                result = response.json()
                if result["status"] == "success":
                    st.dataframe(result["data"]["data"], use_container_width=True)
                else:
                    st.error(result["msg"])

        elif search_type == "Date Range":
            selected = st.selectbox("Select Employee ID", list(emp_options.keys()), key="daterange_emp_select")

            col1, col2 = st.columns(2)
            with col1:
                start_date = st.date_input("Start Date")
            with col2:
                end_date = st.date_input("End Date")

            if st.button("Get Attendance"):
                response = get_attendance_by_date_range(
                    emp_options[selected],
                    str(start_date),
                    str(end_date)
                )
                result = response.json()
                if result["status"] == "success":
                    st.dataframe(result["data"]["data"], use_container_width=True)
                else:
                    st.error(result["msg"])


# ─────────────────────────────────────────────
# SIDEBAR NAVIGATION
# ─────────────────────────────────────────────

if st.session_state.page != "Login":
    with st.sidebar:

        st.markdown("""
            <div style='padding: 10px 0px 20px 0px;'>
                <h2 style='margin:0;'> EMS</h2>
                <p style='opacity:0.5; font-size:0.8rem; margin:0;'>Employee Management System</p>
            </div>
        """, unsafe_allow_html=True)

        st.divider()

        # Page navigation
        page = st.selectbox(
            "Navigate",
            ["Dashboard", "Employee", "Department", "Attendance"],
            index=["Dashboard", "Employee", "Department", "Attendance"].index(
                st.session_state.page if st.session_state.page in
                ["Dashboard", "Employee", "Department", "Attendance"] else "Dashboard"
            )
        )

        if page != st.session_state.page:
            st.session_state.page = page
            st.rerun()

        st.divider()

        # Theme toggle
        label = " Light Mode" if st.session_state.theme == "dark" else "🌙 Dark Mode"
        if st.button(label, width='stretch'):
            st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
            st.rerun()

        st.divider()

        # User info
        if "user" in st.session_state:
            st.markdown(f" **{st.session_state.user}**")

        # Logout
        if st.button(" Logout", width='stretch'):
            st.session_state.page = "Login"
            st.session_state.logged_in = False
            st.rerun()


# ─────────────────────────────────────────────
# MAIN APP
# ─────────────────────────────────────────────

if st.session_state.page == "Login":
    show_login()

elif st.session_state.page == "Dashboard":
    show_dashboard()

elif st.session_state.page == "Employee":
    show_employee()

elif st.session_state.page == "Department":
    show_department()

elif st.session_state.page == "Attendance":
    show_attendance()

