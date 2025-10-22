from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk # pip install pillow
import mysql.connector
from tkinter import messagebox



class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")


        #================= Variables =================#
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_std_roll = StringVar()
        self.var_std_dob = StringVar()
        self.var_std_email = StringVar()
        self.var_std_phone = StringVar()
        self.var_std_address = StringVar()
        self.var_std_teacher = StringVar()
        self.var_gender = StringVar()
        self.var_class_div = StringVar()
        # 1st Image
        img = Image.open(r"collegeImages\360_F_420871138_xnYQlUAlMx3k5zsJq4Ay3ktynVE8Rv2F.jpg")
        # img = img.resize((510,160), Image.ANTIALIAS)
        img = img.resize((440, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        self.btn_1 = Button(self.root,image=self.photoimg, cursor="hand2")
        self.btn_1.place(x=0, y=0, width=440, height=130)
        # 2nd Image
        img1 = Image.open(r"collegeImages\graduates-2020-and-2021-Spelman-College-Commencement-2021.webp")
        img1 = img1.resize((440, 130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        self.btn_2 = Button(self.root,image=self.photoimg1, cursor="hand2")
        self.btn_2.place(x=440, y=0, width=440, height=130)
        # 3rd Image
        img2 = Image.open(r"collegeImages\walking-happy-girl-friends-university-600nw-2477767447.webp")
        img2 = img2.resize((440, 130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        self.btn_3 = Button(self.root,image=self.photoimg2, cursor="hand2")
        self.btn_3.place(x=880, y=0, width=440, height=130)

        # Background Image
        img3 = Image.open(r"collegeImages\bgimg-ptrk-5.jpg")
        img3 = img3.resize((1530, 710), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_lbl = Label(self.root,image=self.photoimg3, bd=2, relief=RIDGE)
        bg_lbl.place(x=0, y=130, width=1530, height=710)
        # Title Label
        title_lbl = Label(bg_lbl, text="STUDENT MANAGEMENT SYSTEM", font=("times new roman", 24, "bold"), bg="white", fg="blue")
        title_lbl.place(x=10, y=5, width=1250, height=35)
        # manage Frame
        manage_frame = Frame(bg_lbl, bd=2, relief=RIDGE, bg="white")
        manage_frame.place(x=10, y=45, width=1250, height=665)

        #left frame
        Dataleft_frame = LabelFrame(manage_frame, bd=2,padx=2, relief=RIDGE, text="Student Information", font=("times new roman", 15, "bold"), bg="white", fg="blue")
        Dataleft_frame.place(x=10, y=10, width=605, height=440)
        # current course label information
        std_lbl_info_frame = LabelFrame(Dataleft_frame, bd=2,padx=2, relief=SUNKEN, text="Current Course Information", font=("times new roman", 12, "bold"), bg="white", fg="Red")
        std_lbl_info_frame.place(x=0, y=0, width=595, height=100)
        #labels
        # Department  label
        dep_label = Label(std_lbl_info_frame, text="Department", font=("times new roman", 12, "bold"), bg="white")
        dep_label.grid(row=0, column=0, padx=10, sticky=W)
        # combo box
        dep_combo = ttk.Combobox(std_lbl_info_frame, textvariable=self.var_dep, font=("times new roman", 12, "bold"), state="readonly", width=17)
        dep_combo["values"] = ("Select Department", "Computer Science", "IT", "Civil", "Mechanical", "Electrical","ECE","AI & ML")
        dep_combo.current(0) # set the default value
        dep_combo.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        # Course  label
        course_label = Label(std_lbl_info_frame, text="Course", font=("times new roman", 12, "bold"), bg="white")
        course_label.grid(row=0, column=2, padx=10, sticky=W)
        # combo box
        course_combo = ttk.Combobox(std_lbl_info_frame,textvariable=self.var_course, font=("times new roman",12, "bold"), state="readonly", width=17)
        course_combo["values"] = ("Select Course", "FE", "SE", "TE", "BE")
        course_combo.current(0) # set the default value
        course_combo.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        # Year  label
        year_label = Label(std_lbl_info_frame, text="Year", font=("times new roman", 12, "bold"), bg="white")
        year_label.grid(row=1, column=0, padx=10, sticky=W)
        # combo box
        year_combo = ttk.Combobox(std_lbl_info_frame,textvariable=self.var_year, font=("times new roman", 12, "bold"), state="readonly", width=17)
        year_combo["values"] = ("Select Year", "2022-23", "2023-24", "2024-25", "2025-26", "2026-27")
        year_combo.current(0) # set the default value
        year_combo.grid(row=1, column=1, padx=10, pady=5, sticky=W)

        # Semester  label
        sem_label = Label(std_lbl_info_frame, text="Semester", font=("times new roman", 12, "bold"), bg="white")
        sem_label.grid(row=1, column=2, padx=10, sticky=W)
        # combo box
        sem_combo = ttk.Combobox(std_lbl_info_frame,textvariable=self.var_semester, font=("times new roman", 12, "bold"), state="readonly", width=17)
        sem_combo["values"] = ("Select Semester", "Semester 1", "Semester 2", "Semester 3", "Semester 4", "Semester 5", "Semester 6", "Semester 7", "Semester 8")
        sem_combo.current(0) # set the default value
        sem_combo.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        #student label information
        std_lbl_info_frame = LabelFrame(Dataleft_frame, bd=2,padx=2, relief=SUNKEN, text="Student Personal Information", font=("times new roman", 12, "bold"), bg="white", fg="Red")
        std_lbl_info_frame.place(x=0, y=105, width=595, height=250)
        # Student ID  label
        studentId_label = Label(std_lbl_info_frame, text="ID:", font=("times new roman", 12, "bold"), bg="white")
        studentId_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
        # entry box
        studentId_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_id, width=20, font=("times new roman", 12, "bold"))
        studentId_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)


        # Student name  label
        studentName_label = Label(std_lbl_info_frame, text="Name:", font=("times new roman", 12, "bold"), bg="white")
        studentName_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)
        # entry box
        studentName_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_name, width=20, font=("times new roman", 12, "bold"))
        studentName_entry.grid(row=1, column=1, padx=10, pady=5, sticky=W)


        # roll no  label
        rollno_label = Label(std_lbl_info_frame, text="Roll No:", font=("times new roman", 12, "bold"), bg="white")
        rollno_label.grid(row=2, column=0, padx=10, pady=5, sticky=W)
        # entry box
        rollno_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_roll, width=20, font=("times new roman", 12, "bold"))
        rollno_entry.grid(row=2, column=1, padx=10, pady=5, sticky=W)


        # dob  label
        dob_label = Label(std_lbl_info_frame, text="D.O.B:", font=("times new roman", 12, "bold"), bg="white")
        dob_label.grid(row=3, column=0, padx=10, pady=5, sticky=W)
        # entry box
        dob_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_dob, width=20, font=("times new roman", 12, "bold"))
        dob_entry.grid(row=3, column=1, padx=10, pady=5, sticky=W)


        # Email  label
        email_label = Label(std_lbl_info_frame, text="Email:", font=("times new roman", 12, "bold"), bg="white")
        email_label.grid(row=4, column=0, padx=10, pady=5, sticky=W)
        # entry box
        email_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_email, width=20, font=("times new roman", 12, "bold"))
        email_entry.grid(row=4, column=1, padx=10, pady=5, sticky=W)


        # Phone  label
        phone_label = Label(std_lbl_info_frame, text="Phone:", font=("times new roman", 12, "bold"), bg="white")
        phone_label.grid(row=3, column=2, padx=10, pady=5, sticky=W)
        # entry box
        phone_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_phone, width=20, font=("times new roman", 12, "bold"))
        phone_entry.grid(row=3, column=3, padx=10, pady=5, sticky=W)


        # Address  label
        address_label = Label(std_lbl_info_frame, text="Address:", font=("times new roman", 12, "bold"), bg="white")
        address_label.grid(row=2, column=2, padx=10, pady=5, sticky=W)
        # entry box
        address_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_address, width=20, font=("times new roman", 12, "bold"))
        address_entry.grid(row=2, column=3, padx=10, pady=5, sticky=W)


        # Teacher Name  label
        teacherName_label = Label(std_lbl_info_frame, text="Teacher Name:", font=("times new roman", 12, "bold"), bg="white")
        teacherName_label.grid(row=1, column=2, padx=10, pady=5, sticky=W)
        # entry box
        teacherName_entry = ttk.Entry(std_lbl_info_frame,textvariable=self.var_std_teacher, width=20, font=("times new roman", 12, "bold"))
        teacherName_entry.grid(row=1, column=3, padx=10, pady=5, sticky=W)


        #gender  label
        gender_label = Label(std_lbl_info_frame, text="Gender:", font=("times new roman", 12, "bold"), bg="white")
        gender_label.grid(row=0, column=2, padx=10, pady=5, sticky=W)
        # combo box
        gender_combo = ttk.Combobox(std_lbl_info_frame,textvariable=self.var_gender, font=("times new roman",
        12, "bold"), state="readonly", width=17)
        gender_combo["values"] = ("Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        #class division  label
        classdiv_label = Label(std_lbl_info_frame, text="Division:", font=("times new roman", 12, "bold"), bg="white")
        classdiv_label.grid(row=4, column=2, padx=10, pady=5, sticky=W)
        # combo box
        classdiv_combo = ttk.Combobox(std_lbl_info_frame,textvariable=self.var_class_div, font=("times new roman", 12, "bold"), state="readonly", width=17)
        classdiv_combo["values"] = ("X", "Y")
        classdiv_combo.current(0)
        classdiv_combo.grid(row=4, column=3, padx=10, pady=5, sticky=W)

        # buttons frame
        btn_frame = Frame(Dataleft_frame, bd=2, relief=RIDGE, bg="white",padx=34)
        btn_frame.place(x=0, y=360, width=595, height=35)
        # add button
        add_btn = Button(btn_frame,command=self.add_student, text="Add", font=("times new roman", 12, "bold"), bg="green", fg="white", width=13, cursor="hand2")
        add_btn.grid(row=0, column=0, padx=1)
        # update button
        update_btn = Button(btn_frame,command=self.update_data, text="Update", font=("times new roman", 12, "bold"), bg="blue", fg="white", width=13, cursor="hand2")
        update_btn.grid(row=0, column=1, padx=1)
        # delete button
        delete_btn = Button(btn_frame,command=self.delete_data, text="Delete", font=("times new roman", 12, "bold"), bg="red", fg="white", width=13, cursor="hand2")
        delete_btn.grid(row=0, column=2, padx=1)
        # clear button
        clear_btn = Button(btn_frame,command=self.clear_data, text="Clear", font=("times new roman", 12, "bold"), bg="orange", fg="white", width=13, cursor="hand2")
        clear_btn.grid(row=0, column=3, padx=1)


        # Right Frame
        DataRight_frame = LabelFrame(manage_frame, bd=2,padx=2, relief=RIDGE, text="Student Details", font=("times new roman", 15, "bold"), bg="white", fg="blue")
        DataRight_frame.place(x=627, y=10, width=605, height=440)
        #img on right frame
        img4 = Image.open(r"collegeImages\images.jpg")
        img4 = img4.resize((595, 120), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        bg_lbl = Label(DataRight_frame,image=self.photoimg4, bd=2, relief=RIDGE)
        bg_lbl.place(x=0, y=0, width=595, height=130)
        #search system frame
        Search_frame = LabelFrame(DataRight_frame, bd=2,padx=2, relief=RIDGE, text="Search Student Information", font=("times new roman", 12, "bold"), bg="white", fg="red")
        Search_frame.place(x=0, y=135, width=595, height=70)
        # search by label
        search_label = Label(Search_frame, text="Search By:", font=("times new roman", 12, "bold"), bg="white")
        search_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
        # combo box
        self.var_combo_search = StringVar()
        search_combo = ttk.Combobox(Search_frame, textvariable=self.var_combo_search, font=("times new roman",
        12, "bold"), state="readonly", width=15)
        search_combo["values"] = ("Select", "Roll No", "Phone No", "Student ID")
        search_combo.current(0) # set the default value
        search_combo.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        # search entry
        self.var_search = StringVar()
        search_entry = ttk.Entry(Search_frame, textvariable=self.var_search, font=("times new roman", 12, "bold"), width=10)
        search_entry.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        # search button
        search_btn = Button(Search_frame, command=self.search_data, text="Search", font=("times new roman", 12, "bold"), bg="blue", fg="white", width=7, cursor="hand2")
        search_btn.grid(row=0, column=3, padx=10, pady=5, sticky=W)
        # show all button
        showall_btn = Button(Search_frame, command=self.show_all, text="Show All", font=("times new roman", 12, "bold"), bg="green", fg="white", width=7, cursor="hand2")
        showall_btn.grid(row=0, column=4, padx=10, pady=5, sticky=W)

        # Student table frame and scroll bar
        table_frame = Frame(DataRight_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=0, y=210, width=595, height=210)
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(table_frame, columns=("dep", "course", "year", "sem", "id", "name", "division", "rollno", "gender", "dob", "email", "phone","address","teacher"), yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        self.student_table.pack(fill=BOTH, expand=1)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("division", text="Division")
        self.student_table.heading("rollno", text="Roll No")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("dob", text="D.O.B")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher Name")
        self.student_table["show"] = "headings"
        self.student_table.column("dep", width=100)
        self.student_table.column("course", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("sem", width=100)
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=100)
        self.student_table.column("rollno", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=100)
        self.student_table.column("phone", width=100)
        self.student_table.column("address", width=100)
        self.student_table.column("teacher", width=100)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

# add method
    def add_student(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Rajdip@2005", database="stdMngSys",port=3307)
                my_cursor = conn.cursor()
                my_cursor.execute("INSERT INTO student (dep,course,year,semester,student_id, name,division,roll,gender,dob,email,phone, adress, teacher) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s,%s)", (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_id.get(),
                    self.var_std_name.get(),
                    self.var_class_div.get(),
                    self.var_std_roll.get(),
                    self.var_gender.get(),
                    self.var_std_dob.get(),
                    self.var_std_email.get(),
                    self.var_std_phone.get(),
                    self.var_std_address.get(),
                    self.var_std_teacher.get()

                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student added successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Error due to {str(e)}", parent=self.root)

    # fetch data method
       # fetch data method
    def fetch_data(self):
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Rajdip@2005",
            database="stdMngSys",
            port=3307
        )
        my_cursor = conn.cursor()
        # Explicitly select columns in the correct order
        my_cursor.execute("""
            SELECT * FROM student
        """)
        data = my_cursor.fetchall()

        if len(data) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
        conn.close()

    # get cursor method (fixed order)
    def get_cursor(self, event=""):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        data = content["values"]

        if not data:
            return

        # match exact column order from SELECT above
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_class_div.set(data[6])      # division
        self.var_std_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_std_dob.set(data[9])
        self.var_std_email.set(data[10])
        self.var_std_phone.set(data[11])
        self.var_std_address.set(data[12])   # 'adress' column in DB
        self.var_std_teacher.set(data[13])


    # update method
    def update_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                Update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
                if Update > 0:
                    conn = mysql.connector.connect(host="localhost", username="root", password="Rajdip@2005", database="stdMngSys",port=3307)
                    my_cursor = conn.cursor()
                    my_cursor.execute("UPDATE student SET dep=%s, course=%s, year=%s, semester=%s, name=%s, division=%s, roll=%s, gender=%s, dob=%s, email=%s, phone=%s, adress=%s, teacher=%s WHERE student_id=%s", (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_class_div.get(),
                        self.var_std_roll.get(),
                        self.var_gender.get(),
                        self.var_std_dob.get(),
                        self.var_std_email.get(),
                        self.var_std_phone.get(),
                        self.var_std_address.get(),
                        self.var_std_teacher.get(),
                        self.var_std_id.get()
                    ))
                else:
                    if not Update:
                        return
                    
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student details updated successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Error due to {str(e)}", parent=self.root)
                conn.close()
                self.fetch_data()
                messagebox.showinfo("Success", "Student details updated successfully", parent=self.root)

    # delete method
    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID must be required", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Delete", "Do you want to delete this student?", parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host="localhost", username="root", password="Rajdip@2005", database="stdMngSys",port=3307)
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student WHERE student_id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql, val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student deleted successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Error due to {str(e)}", parent=self.root)
                conn.close()
                self.fetch_data()
                messagebox.showinfo("Success", "Student deleted successfully", parent=self.root)


    # clear method
    def clear_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_class_div.set("")
        self.var_std_roll.set("")
        self.var_gender.set("")
        self.var_std_dob.set("")
        self.var_std_email.set("")
        self.var_std_phone.set("")
        self.var_std_address.set("")
        self.var_std_teacher.set("")


    # search method
    def search_data(self):
        if self.var_combo_search.get() == "Select" or self.var_search.get() == "":
            messagebox.showerror("Error", "Please select search criteria and enter search term", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Rajdip@2005", database="stdMngSys",port=3307)
                my_cursor = conn.cursor()
                sql = ""
                if self.var_combo_search.get() == "Roll No":
                    sql = "SELECT * FROM student WHERE roll=%s"
                elif self.var_combo_search.get() == "Phone No":
                    sql = "SELECT * FROM student WHERE phone=%s"
                elif self.var_combo_search.get() == "Student ID":
                    sql = "SELECT * FROM student WHERE student_id=%s"
                val = (self.var_search.get(),)
                my_cursor.execute(sql, val)
                data = my_cursor.fetchall()
                if len(data) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    for i in data:
                        self.student_table.insert("", END, values=i)
                else:
                    messagebox.showinfo("Info", "No records found", parent=self.root)
                conn.close()
            except Exception as e:
                messagebox.showerror("Error", f"Error due to {str(e)}", parent=self.root)
            finally:
                conn.close()
                self.var_combo_search.set("Select")
                self.var_search.set("")

    # show all method
    def show_all(self):
        self.fetch_data()

        

if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()



    


        


