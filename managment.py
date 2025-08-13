from tkinter import *
from tkinter import ttk
import mysql.connector
from tkinter import messagebox

class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1400x750+0+0")

        # ------------------ Variables ------------------
        self.Nameoftablets = StringVar()
        self.ref = StringVar()
        self.Dose = StringVar()
        self.NumberofTablets = StringVar()
        self.Lot = StringVar()
        self.Issuedate = StringVar()
        self.ExpDate = StringVar()
        self.DailyDose = StringVar()
        self.sideEffect = StringVar()
        self.FurtherInformation = StringVar()
        self.StorageAdvice = StringVar()
        self.DrivingUsingMachine = StringVar()
        self.HowToUseMedication = StringVar()
        self.PatientId = StringVar()
        self.nhsNumber = StringVar()
        self.PatientName = StringVar()
        self.DateofBirth = StringVar()
        self.PatientAddress = StringVar()

        # ------------------ Title ------------------
        lbtitle = Label(self.root, bd=10, relief=RIDGE,
                        text="HOSPITAL MANAGEMENT SYSTEM",
                        fg="red", bg="white",
                        font=("times new roman", 28, "bold"))
        lbtitle.pack(side=TOP, fill=X)

        # ================= Scrollable area for main frames =================
        main_frame = Frame(self.root, bd=10, relief=RIDGE)
        main_frame.place(x=5, y=80, width=1385, height=360)

        canvas = Canvas(main_frame)
        v_scroll = Scrollbar(main_frame, orient=VERTICAL, command=canvas.yview)
        h_scroll = Scrollbar(main_frame, orient=HORIZONTAL, command=canvas.xview)

        canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

        scrollable_frame = Frame(canvas)
        def _on_frame_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        scrollable_frame.bind("<Configure>", _on_frame_configure)
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.pack(side=LEFT, fill=BOTH, expand=True)
        v_scroll.pack(side=RIGHT, fill=Y)
        h_scroll.pack(side=BOTTOM, fill=X)

        DataFrameLeft = LabelFrame(scrollable_frame, bd=8, relief=RIDGE, padx=8,
                                   font=("times new roman", 11, "bold"), text="Patient Information")
        DataFrameLeft.grid(row=0, column=0, padx=6, pady=6, sticky="n")
        DataFrameLeft.grid_columnconfigure(1, weight=1)
        DataFrameLeft.grid_columnconfigure(3, weight=1)

        DataFrameRight = LabelFrame(scrollable_frame, bd=8, relief=RIDGE, padx=8,
                                    font=("times new roman", 11, "bold"), text="Prescription")
        DataFrameRight.grid(row=0, column=1, padx=6, pady=6, sticky="nsew")
        scrollable_frame.grid_columnconfigure(1, weight=1)
        DataFrameRight.grid_rowconfigure(0, weight=1)
        DataFrameRight.grid_columnconfigure(0, weight=1)

        # ---------------- Left Frame widgets ----------------
        lblNameTablet = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Name Of Tablets", padx=2, pady=6)
        lblNameTablet.grid(row=0, column=0, sticky=W)
        comNameTablet = ttk.Combobox(DataFrameLeft, textvariable=self.Nameoftablets, state="readonly",
                                     font=("arial", 11), width=30)
        comNameTablet['value'] = ("Nice", "Corona Vacacine", "Acetaminophen", "Adderall", "Amlodipine", "Ativan")
        comNameTablet.current(0)
        comNameTablet.grid(row=0, column=1, padx=4, pady=2, sticky="ew")

        lblref = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Reference No:", padx=2)
        lblref.grid(row=1, column=0, sticky=W)
        txtref = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.ref, width=32)
        txtref.grid(row=1, column=1, padx=4, pady=2, sticky="ew")

        lblDose = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Dose:", padx=2, pady=2)
        lblDose.grid(row=2, column=0, sticky=W)
        txtDose = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.Dose, width=32)
        txtDose.grid(row=2, column=1, padx=4, pady=2, sticky="ew")

        lblNoOfTablets = Label(DataFrameLeft, font=("arial", 11, "bold"), text="No Of Tablets:", padx=2, pady=2)
        lblNoOfTablets.grid(row=3, column=0, sticky=W)
        txtNoOfTablets = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.NumberofTablets, width=32)
        txtNoOfTablets.grid(row=3, column=1, padx=4, pady=2, sticky="ew")

        lblLot = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Lot:", padx=2, pady=2)
        lblLot.grid(row=4, column=0, sticky=W)
        txtLot = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.Lot, width=32)
        txtLot.grid(row=4, column=1, padx=4, pady=2, sticky="ew")

        lblIssueDate = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Issue Date:", padx=2, pady=2)
        lblIssueDate.grid(row=5, column=0, sticky=W)
        txtIssueDate = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.Issuedate, width=32)
        txtIssueDate.grid(row=5, column=1, padx=4, pady=2, sticky="ew")

        lblExpDate = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Exp Date:", padx=2, pady=2)
        lblExpDate.grid(row=6, column=0, sticky=W)
        txtExpDate = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.ExpDate, width=32)
        txtExpDate.grid(row=6, column=1, padx=4, pady=2, sticky="ew")

        lblDailyDose = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Daily Dose:", padx=2, pady=2)
        lblDailyDose.grid(row=7, column=0, sticky=W)
        txtDailyDose = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.DailyDose, width=32)
        txtDailyDose.grid(row=7, column=1, padx=4, pady=2, sticky="ew")

        lblSideEffect = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Side Effect:", padx=2, pady=2)
        lblSideEffect.grid(row=8, column=0, sticky=W)
        txtSideEffect = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.sideEffect, width=32)
        txtSideEffect.grid(row=8, column=1, padx=4, pady=2, sticky="ew")

        # right-side fields inside DataFrameLeft (2nd column group)
        lblFurtherInfo = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Further Information", padx=2)
        lblFurtherInfo.grid(row=0, column=2, sticky=W)
        txtFurtherInfo = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.FurtherInformation, width=32)
        txtFurtherInfo.grid(row=0, column=3, padx=6, pady=2, sticky="ew")

        lblBloodPressure = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Blood Pressure", padx=2, pady=2)
        lblBloodPressure.grid(row=1, column=2, sticky=W)
        txtBloodPressure = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.DrivingUsingMachine, width=32)
        txtBloodPressure.grid(row=1, column=3, padx=6, pady=2, sticky="ew")

        lblStorage = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Storage Advice:", padx=2, pady=2)
        lblStorage.grid(row=2, column=2, sticky=W)
        txtStorage = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.StorageAdvice, width=32)
        txtStorage.grid(row=2, column=3, padx=6, pady=2, sticky="ew")

        lblMedicine = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Medication", padx=2, pady=2)
        lblMedicine.grid(row=3, column=2, sticky=W)
        txtMedicine = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.HowToUseMedication, width=32)
        txtMedicine.grid(row=3, column=3, padx=6, pady=2, sticky="ew")

        lblPatientId = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Patient Id", padx=2, pady=2)
        lblPatientId.grid(row=4, column=2, sticky=W)
        txtPatientId = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.PatientId, width=32)
        txtPatientId.grid(row=4, column=3, padx=6, pady=2, sticky="ew")

        lblNhsNumber = Label(DataFrameLeft, font=("arial", 11, "bold"), text="NHS Number", padx=2, pady=2)
        lblNhsNumber.grid(row=5, column=2, sticky=W)
        txtNhsNumber = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.nhsNumber, width=32)
        txtNhsNumber.grid(row=5, column=3, padx=6, pady=2, sticky="ew")

        lblPatientName = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Patient Name", padx=2, pady=2)
        lblPatientName.grid(row=6, column=2, sticky=W)
        txtPatientName = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.PatientName, width=32)
        txtPatientName.grid(row=6, column=3, padx=6, pady=2, sticky="ew")

        lblDateOfBirth = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Date Of Birth", padx=2, pady=2)
        lblDateOfBirth.grid(row=7, column=2, sticky=W)
        txtDateOfBirth = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.DateofBirth, width=32)
        txtDateOfBirth.grid(row=7, column=3, padx=6, pady=2, sticky="ew")

        lblPatientAddress = Label(DataFrameLeft, font=("arial", 11, "bold"), text="Patient Address", padx=2, pady=2)
        lblPatientAddress.grid(row=8, column=2, sticky=W)
        txtPatientAddress = Entry(DataFrameLeft, font=("arial", 11), textvariable=self.PatientAddress, width=32)
        txtPatientAddress.grid(row=8, column=3, padx=6, pady=2, sticky="ew")

        # ---------------- Right Frame widgets ----------------
        self.txtPrescription = Text(DataFrameRight, font=('arial', 11), padx=4, pady=6)
        self.txtPrescription.grid(row=0, column=0, padx=4, pady=4, sticky="nsew")

        # ================= Buttons frame (below scroll area) =================
        Buttonframe = Frame(self.root, bd=8, relief=RIDGE)
        Buttonframe.place(x=5, y=445, width=1385, height=60)
        
        # FIX: Poori row ko responsive banana.
        for i in range(6):
            Buttonframe.grid_columnconfigure(i, weight=1)

        btnPrescription = Button(Buttonframe, command=self.iPrecription, text="Prescription", bg="green",
                                 fg="white", font=('arial', 11, "bold"), height=1)
        # FIX: width hata diya aur sticky="ew" lagaya taaki button poori available space le le.
        btnPrescription.grid(row=0, column=0, padx=3, pady=6, sticky="ew")

        btnPrescriptionData = Button(Buttonframe, text="Prescription Data", bg="green", fg="white",
                                     font=('arial', 11, "bold"), height=1, command=self.iPrescriptionData)
        btnPrescriptionData.grid(row=0, column=1, padx=3, pady=6, sticky="ew")

        btnUpdate = Button(Buttonframe, command=self.update_data, text="Update", bg="green", fg="white",
                           font=('arial', 11, "bold"), height=1)
        btnUpdate.grid(row=0, column=2, padx=3, pady=6, sticky="ew")

        btnDelete = Button(Buttonframe, command=self.idelete, text="Delete", bg="green", fg="white",
                           font=('arial', 11, "bold"), height=1)
        btnDelete.grid(row=0, column=3, padx=3, pady=6, sticky="ew")

        btnClear = Button(Buttonframe, command=self.clear, text="Clear", bg="green", fg="white",
                          font=('arial', 11, "bold"), height=1)
        btnClear.grid(row=0, column=4, padx=3, pady=6, sticky="ew")

        btnExit = Button(Buttonframe, command=self.iExit, text="Exit", bg="green", fg="white",
                         font=('arial', 11, "bold"), height=1)
        btnExit.grid(row=0, column=5, padx=3, pady=6, sticky="ew")

        # ================= Table area (bottom) =================
        Detailsframe = Frame(self.root, bd=8, relief=RIDGE)
        Detailsframe.place(x=5, y=510, width=1385, height=175)

        scroll_x = ttk.Scrollbar(Detailsframe, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(Detailsframe, orient=VERTICAL)

        self.hospital_table = ttk.Treeview(Detailsframe, columns=(
            "nameoftable", "ref", "dose", "nooftablets", "lot", "issuedate",
            "expdate", "dailydose", "storage", "nhsnumber", "pname", "dob", "address"
        ), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.hospital_table.xview)
        scroll_y.config(command=self.hospital_table.yview)

        # Headings
        self.hospital_table.heading("ref", text="Reference No.")
        self.hospital_table.heading("nameoftable", text="Name Of Table")
        self.hospital_table.heading("dose", text="Dose")
        self.hospital_table.heading("nooftablets", text="No Of Tablets")
        self.hospital_table.heading("lot", text="Lot")
        self.hospital_table.heading("issuedate", text="Issue Date")
        self.hospital_table.heading("expdate", text="Exp Date")
        self.hospital_table.heading("dailydose", text="Daily Dose")
        self.hospital_table.heading("storage", text="Storage")
        self.hospital_table.heading("nhsnumber", text="NHS Number")
        self.hospital_table.heading("pname", text="Patient Name")
        self.hospital_table.heading("dob", text="DOB")
        self.hospital_table.heading("address", text="Address")

        self.hospital_table["show"] = "headings"

        # Column widths (adjust as you like)
        for col in ("nameoftable", "ref", "dose", "nooftablets", "lot", "issuedate",
                    "expdate", "dailydose", "storage", "nhsnumber", "pname", "dob", "address"):
            self.hospital_table.column(col, width=90, anchor=CENTER)

        self.hospital_table.pack(fill=BOTH, expand=1)

        # Bind selection
        self.hospital_table.bind("<<TreeviewSelect>>", self.get_cursor)

        # Fill table initially
        try:
            self.fetch_data()
        except Exception:
            pass

    # ================= Functionality Methods (kept same as your original logic) =================
    def iPrescriptionData(self):
        if self.Nameoftablets.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Test@123", database="mydata")
                my_cursor = conn.cursor()
                my_cursor.execute("INSERT INTO hospital VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                    self.Nameoftablets.get(),
                    self.ref.get(),
                    self.Dose.get(),
                    self.NumberofTablets.get(),
                    self.Lot.get(),
                    self.Issuedate.get(),
                    self.ExpDate.get(),
                    self.DailyDose.get(),
                    self.StorageAdvice.get(),
                    self.nhsNumber.get(),
                    self.PatientName.get(),
                    self.DateofBirth.get(),
                    self.PatientAddress.get()
                ))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Record has been inserted")
                self.fetch_data()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error inserting data:\n{err}\n\nPlease check your DB settings.")
            except Exception as e:
                messagebox.showerror("General Error", f"An unexpected error occurred:\n{str(e)}")

    def update_data(self):
        try:
            conn = mysql.connector.connect(host='localhost', username='root', password='Test@123', database='mydata')
            my_cursor = conn.cursor()
            my_cursor.execute("UPDATE hospital SET Nameoftablets=%s,Dose=%s,Numbersoftablets=%s,Lot=%s,issuedate=%s,expdate=%s,dailydose=%s,storage=%s,nhsnumber=%s,patientname=%s,DOB=%s,patientaddress=%s WHERE Reference_No=%s", (
                self.Nameoftablets.get(),
                self.Dose.get(),
                self.NumberofTablets.get(),
                self.Lot.get(),
                self.Issuedate.get(),
                self.ExpDate.get(),
                self.DailyDose.get(),
                self.StorageAdvice.get(),
                self.nhsNumber.get(),
                self.PatientName.get(),
                self.DateofBirth.get(),
                self.PatientAddress.get(),
                self.ref.get()
            ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Record updated successfully!")
            self.fetch_data()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error updating data:\n{err}")
        except Exception as e:
            messagebox.showerror("General Error", f"An unexpected error occurred during update:\n{str(e)}")

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Test@123", database="mydata")
            my_cursor = conn.cursor()
            self.hospital_table.delete(*self.hospital_table.get_children())
            my_cursor.execute("SELECT * FROM hospital")
            rows = my_cursor.fetchall()
            if len(rows) != 0:
                for i in rows:
                    self.hospital_table.insert("", END, values=i)
            conn.close()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error fetching data:\n{err}\n\nPlease check your DB settings.")
        except Exception as e:
            messagebox.showerror("General Error", f"An unexpected error occurred during data fetch:\n{str(e)}")

    def get_cursor(self, event=""):
        cursor_row = self.hospital_table.focus()
        content = self.hospital_table.item(cursor_row)
        row = content.get("values", [])
        if not row:
            return
        self.Nameoftablets.set(row[0])
        self.ref.set(row[1])
        self.Dose.set(row[2])
        self.NumberofTablets.set(row[3])
        self.Lot.set(row[4])
        self.Issuedate.set(row[5])
        self.ExpDate.set(row[6])
        self.DailyDose.set(row[7])
        self.StorageAdvice.set(row[8])
        self.nhsNumber.set(row[9])
        self.PatientName.set(row[10])
        self.DateofBirth.set(row[11])
        self.PatientAddress.set(row[12])

    def iPrecription(self):
        self.txtPrescription.delete("1.0", END)
        self.txtPrescription.insert(END, "Name of Tablets:\t\t" + self.Nameoftablets.get() + "\n")
        self.txtPrescription.insert(END, "Reference No:\t\t" + self.ref.get() + "\n")
        self.txtPrescription.insert(END, "Dose:\t\t\t" + self.Dose.get() + "\n")
        self.txtPrescription.insert(END, "No Of Tablets:\t\t" + self.NumberofTablets.get() + "\n")
        self.txtPrescription.insert(END, "Lot:\t\t\t" + self.Lot.get() + "\n")
        self.txtPrescription.insert(END, "Issue Date:\t\t" + self.Issuedate.get() + "\n")
        self.txtPrescription.insert(END, "Exp Date:\t\t" + self.ExpDate.get() + "\n")
        self.txtPrescription.insert(END, "Daily Dose:\t\t" + self.DailyDose.get() + "\n")
        self.txtPrescription.insert(END, "Side Effect:\t\t" + self.sideEffect.get() + "\n")
        self.txtPrescription.insert(END, "Further Information:\t" + self.FurtherInformation.get() + "\n")
        self.txtPrescription.insert(END, "Storage Advice:\t\t" + self.StorageAdvice.get() + "\n")
        self.txtPrescription.insert(END, "Blood Pressure:\t\t" + self.DrivingUsingMachine.get() + "\n")
        self.txtPrescription.insert(END, "Medication:\t\t" + self.HowToUseMedication.get() + "\n")
        self.txtPrescription.insert(END, "Patient Id:\t\t" + self.PatientId.get() + "\n")
        self.txtPrescription.insert(END, "NHS Number:\t\t" + self.nhsNumber.get() + "\n")
        self.txtPrescription.insert(END, "Patient Name:\t\t" + self.PatientName.get() + "\n")
        self.txtPrescription.insert(END, "Date Of Birth:\t\t" + self.DateofBirth.get() + "\n")
        self.txtPrescription.insert(END, "Patient Address:\t" + self.PatientAddress.get() + "\n")

    def idelete(self):
        try:
            conn = mysql.connector.connect(host='localhost', username='root', password='Test@123', database='mydata')
            my_cursor = conn.cursor()
            query = "DELETE FROM hospital WHERE Reference_No=%s"
            value = (self.ref.get(),)
            if messagebox.askyesno("Delete Confirmation", "Are you sure you want to delete this patient record?"):
                my_cursor.execute(query, value)
                conn.commit()
                conn.close()
                self.fetch_data()
                messagebox.showinfo("Delete", "Patient has been deleted successfully")
            else:
                messagebox.showinfo("Delete Cancelled", "Patient record deletion cancelled.")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error deleting data:\n{err}\n\nPlease check your DB settings.")
        except Exception as e:
            messagebox.showerror("General Error", f"An unexpected error occurred during delete:\n{str(e)}")

    def clear(self):
        self.Nameoftablets.set("")
        self.ref.set("")
        self.Dose.set("")
        self.NumberofTablets.set("")
        self.Lot.set("")
        self.Issuedate.set("")
        self.ExpDate.set("")
        self.DailyDose.set("")
        self.sideEffect.set("")
        self.FurtherInformation.set("")
        self.StorageAdvice.set("")
        self.DrivingUsingMachine.set("")
        self.HowToUseMedication.set("")
        self.PatientId.set("")
        self.nhsNumber.set("")
        self.PatientName.set("")
        self.DateofBirth.set("")
        self.PatientAddress.set("")
        self.txtPrescription.delete("1.0", END)

    def iExit(self):
        iExit = messagebox.askyesno("Hospital Management System", "Confirm you want to exit")
        if iExit:
            self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = Hospital(root)
    root.mainloop()
