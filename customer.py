from tkinter import *
from PIL import Image,ImageTk 
from tkinter import ttk
import mysql.connector
import random
from tkinter import messagebox

class Customer_window:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel management system")
        self.root.geometry("1295x550+230+220")


        #........RANDOM VARIABLE...............
        self.var_ref=StringVar()
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

        self.var_cust_name=StringVar()
        self.var_mother=StringVar()
        self.var_gender=StringVar()
        self.var_post=StringVar()
        self.var_mobile=StringVar()
        self.var_email=StringVar()
        self.var_nationality=StringVar()
        self.var_address=StringVar()
        self.var_id_proof=StringVar()
        self.var_id_number=StringVar()




        #.............title...............
        lbl_title=Label(self.root,text="ADD CUSTOMER DETAILS",font=("time new roman",18,"bold"),bg="#654321",fg="#FFFDD0",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height='85')


        #.........LOGO.................
        img2=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\Component 1.png")
        img2=img2.resize((230,140),Image.ANTIALIAS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=4,y=8,width=180,height=70)


        #...............label Frame.........
        labelframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer Details",padx=2,font=("time new roman",12,"bold"))
        labelframe.place(x=5,y=85,width=425,height=490)

        #..............label and enrtry.........

        cust_ref_lbl=Label(labelframe,bd=2,text="Customer Ref",font=("arial",12,"bold"),padx=2,pady=6)
        cust_ref_lbl.grid(row=0,column=0,sticky="W")
        entry_ref=ttk.Entry(labelframe,textvariable=self.var_ref,width=22,font=("arial",12,),state="readonly")
        entry_ref.grid(row=0,column=1)

        #cust name
        cust_name_lbl=Label(labelframe,bd=2,text="Customer name",font=("arial",12,"bold"),padx=2,pady=6)
        cust_name_lbl.grid(row=1,column=0,sticky="W")
        entry_name=ttk.Entry(labelframe,textvariable=self.var_cust_name,width=22,font=("arial",12,))
        entry_name.grid(row=1,column=1)

        #mother name
        cust_mother_lbl=Label(labelframe,bd=2,text="Mother name",font=("arial",12,"bold"),padx=2,pady=6)
        cust_mother_lbl.grid(row=2,column=0,sticky="W")
        entry_mother=ttk.Entry(labelframe,textvariable=self.var_mother,width=22,font=("arial",12,))
        entry_mother.grid(row=2,column=1)

        #gender combobox
        cust_gender_lbl=Label(labelframe,bd=2,text="Gender",font=("arial",12,"bold"),padx=2,pady=6)
        cust_gender_lbl.grid(row=3,column=0,sticky="W")
        combo_gender=ttk.Combobox(labelframe,font=("arial",12,),textvariable=self.var_gender,width=20,state="readonly")
        combo_gender["value"]=("Male","Female","Other")
        combo_gender.current(0)
        combo_gender.grid(row=3,column=1)

        
        #postccode
        cust_post_lbl=Label(labelframe,bd=2,text="Postcode",font=("arial",12,"bold"),padx=2,pady=6)
        cust_post_lbl.grid(row=4,column=0,sticky="W")
        entry_post=ttk.Entry(labelframe,textvariable=self.var_post,width=22,font=("arial",12))
        entry_post.grid(row=4,column=1)

        #mobile number
        cust_mob_lbl=Label(labelframe,bd=2,text="Mobile no.",font=("arial",12,"bold"),padx=2,pady=6)
        cust_mob_lbl.grid(row=5,column=0,sticky="W")
        entry_mob=ttk.Entry(labelframe,textvariable=self.var_mobile,width=22,font=("arial",12,))
        entry_mob.grid(row=5,column=1)

        #email
        cust_email_lbl=Label(labelframe,bd=2,text="Email",font=("arial",12,"bold"),padx=2,pady=6)
        cust_email_lbl.grid(row=6,column=0,sticky="W")
        entry_email=ttk.Entry(labelframe,textvariable=self.var_email,width=22,font=("arial",12,))
        entry_email.grid(row=6,column=1)

        #nationality
        cust_national_lbl=Label(labelframe,bd=2,text="Nationality",font=("arial",12,"bold"),padx=2,pady=6)
        cust_national_lbl.grid(row=7,column=0,sticky="W")
        combo_national=ttk.Combobox(labelframe,font=("arial",12,),textvariable=self.var_nationality,width=20,state="readonly")
        combo_national["value"]=("Nepal","India","America","China")
        combo_national.current(0)
        combo_national.grid(row=7,column=1)
        
        #idproof type combobox
        cust_id_lbl=Label(labelframe,bd=2,text="Id proof",font=("arial",12,"bold"),padx=2,pady=6)
        cust_id_lbl.grid(row=8,column=0,sticky="W")
        combo_proof=ttk.Combobox(labelframe,font=("arial",12,),textvariable=self.var_id_proof,width=20,state="readonly")
        combo_proof["value"]=("Citizenship","Birth certificate","Liscene","Passport")
        combo_proof.current(0)
        combo_proof.grid(row=8,column=1)

        #id number
        cust_idno_lbl=Label(labelframe,bd=2,text="Id no.",font=("arial",12,"bold"),padx=2,pady=6)
        cust_idno_lbl.grid(row=9,column=0,sticky="W")
        entry_idno=ttk.Entry(labelframe,textvariable=self.var_id_number,width=22,font=("arial",12,))
        entry_idno.grid(row=9,column=1)
        #adress
        cust_adress_lbl=Label(labelframe,bd=2,text="Adress",font=("arial",12,"bold"),padx=2,pady=6)
        cust_adress_lbl.grid(row=10,column=0,sticky="W")
        entry_adress=ttk.Entry(labelframe,textvariable=self.var_address,width=22,font=("arial",12,))
        entry_adress.grid(row=10,column=1)

        #....................BUTTONS...............................
        button_frame=Frame(labelframe,bd=2,relief=RIDGE)
        button_frame.place(x=0,y=400,width=400,height=40)

        first_btn=Button(button_frame,command=self.add_data,text="ADD",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        first_btn.grid(row=0,column=0,padx=1)

        second_btn=Button(button_frame,command=self.update,text="UPDATE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        second_btn.grid(row=0,column=1,padx=1)

        third_btn=Button(button_frame,command=self.adelete,text="DELETE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        third_btn.grid(row=0,column=2,padx=1)

        fourth_btn=Button(button_frame,command=self.reset,text="RESET",font=("arial",12),bg="#654321",fg="#FFFDD0",width=15)
        fourth_btn.grid(row=0,column=3,padx=1)

        #..............table frame......................
        table=LabelFrame(self.root,bd=2,relief=RIDGE,text="View Details And services",font=("arial",12,"bold"),padx=2)
        table.place(x=435,y=85,width=860,height=490)

        #........search bar......................
        search_bar=Label(table,bd=2,text="Search by:",font=("arial",12,"bold"),bg="red",fg="white")
        search_bar.grid(row=0,column=0,sticky="W")

        self.search_var=StringVar()
        combo_search=ttk.Combobox(table,font=("arial",12,),textvariable=self.search_var,width=20,state="readonly")
        combo_search["value"]=("Mobile","Ref")
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=2)

        self.text_search_var=StringVar()
        entry_search=ttk.Entry(table,font=("arial",13,),textvariable=self.text_search_var,width=20)
        entry_search.grid(row=0,column=2)


        search_btn=Button(table,text="Search",command=self.search,font=("arial",10),bg="#654321",fg="#FFFDD0",width=8)
        search_btn.grid(row=0,column=3,padx=3)

        show_btn=Button(table,text="Show All",font=("arial",10),command=self.fetch_data,bg="#654321",fg="#FFFDD0",width=8)
        show_btn.grid(row=0,column=4,padx=3)

        #........................DATA TABLE........
        detailsframe=Frame(table,bd=2,relief=RIDGE,padx=2)
        detailsframe.place(x=0,y=50,width=850,height=350)

        scroll_x=ttk.Scrollbar(detailsframe,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(detailsframe,orient=VERTICAL)

        self.cust_details_table=ttk.Treeview(detailsframe,columns=("Ref","name","mother","gender","post","mobile","email","nationality","idproof","idnumber","adress"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.cust_details_table.xview)
        scroll_y.config(command=self.cust_details_table.yview)

        self.cust_details_table.heading("Ref",text="Refer NO")
        self.cust_details_table.heading("name",text="Name")
        self.cust_details_table.heading("mother",text="Mother name")
        self.cust_details_table.heading("gender",text="Gender")
        self.cust_details_table.heading("post",text="PostCode")
        self.cust_details_table.heading("mobile",text="Mobile")
        self.cust_details_table.heading("email",text="Email")
        self.cust_details_table.heading("nationality",text="Nationality")
        self.cust_details_table.heading("idproof",text="ID Proof")
        self.cust_details_table.heading("idnumber",text="Id Number")
        self.cust_details_table.heading("adress",text="Address")

        self.cust_details_table["show"]="headings"

        
        self.cust_details_table.column("Ref",width=100)
        self.cust_details_table.column("name",width=100)
        self.cust_details_table.column("mother",width=100)
        self.cust_details_table.column("gender",width=100)
        self.cust_details_table.column("post",width=100)
        self.cust_details_table.column("mobile",width=100)
        self.cust_details_table.column("email",width=100)
        self.cust_details_table.column("nationality",width=100)
        self.cust_details_table.column("idproof",width=100)
        self.cust_details_table.column("idnumber",width=100)
        self.cust_details_table.column("adress",width=100)
        self.cust_details_table.pack(fill =BOTH,expand=1)
        self.cust_details_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()


    def add_data(self):
        if self.var_mobile.get()=="" or self.var_mother.get()=="":
            messagebox.showerror("Error","All fileds are required",parent=self.root)
        else:
             try:
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("INSERT INTO customer VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    (
                        self.var_ref.get(),
                        self.var_cust_name.get(),
                        self.var_mother.get(),
                        self.var_gender.get(),
                        self.var_post.get(),
                        self.var_mobile.get(),
                        self.var_email.get(),
                        self.var_nationality.get(),
                        self.var_id_proof.get(),
                        self.var_id_number.get(),
                        self.var_address.get()
                    )
                )

                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Sucess","Sucess,customer has been added",parent=self.root)
             except Exception as es:
                 messagebox.showwarning("Warning",f"some thing went wrong:{str(es)}",parent=self.root)

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT * FROM customer")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.cust_details_table.delete(*self.cust_details_table.get_children())
            for i in rows:
                self.cust_details_table.insert("",END,values=i) #have to learn this line
            conn.commit()
        conn.close()

    def get_cursor(self,event=""):
        cursor_row=self.cust_details_table.focus()
        content=self.cust_details_table.item(cursor_row)
        row=content["values"]

        self.var_ref.set(row[0]),
        self.var_cust_name.set(row[1]),
        self.var_mother.set(row[2]),
        self.var_gender.set(row[3]),
        self.var_post.set(row[4]),
        self.var_mobile.set(row[5]),
        self.var_email.set(row[6]),
        self.var_nationality.set(row[7]),
        self.var_id_proof.set(row[8]),
        self.var_id_number.set(row[9]),
        self.var_address.set(row[10]),

    def update(self):
        if self.var_mobile.get()=="":
            messagebox.showerror("Error","Please  enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("update customer set Name=%s,Mother=%s,Father=%s,PostCode=%s,Mobile=%s,Email=%s,Nationality=%s,IDproof=%s,Idnumber=%s,Address=%s where Ref=%s",(
                        
                        self.var_cust_name.get(),
                        self.var_mother.get(),
                        self.var_gender.get(),
                        self.var_post.get(),
                        self.var_mobile.get(),
                        self.var_email.get(),
                        self.var_nationality.get(),
                        self.var_id_proof
                        .get(),
                        self.var_id_number.get(),
                        self.var_address.get(),
                        self.var_ref.get()
                    

            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Sucess","Details Updated",parent=self.root)

    def adelete(self):
        mdelete_message=messagebox.askyesno("Hotel Management System","Do you want to delete this customer?",parent=self.root)
        if mdelete_message>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
            my_cursor=conn.cursor()
            query="delete from customer where Ref=%s"
            value=(self.var_ref.get(),)
            my_cursor.execute(query,value)

        else:
            if not mdelete_message:
                return
        conn.commit()
        self.fetch_data()
        conn.close()

    def reset(self):
        self.var_cust_name.set(""),
        self.var_mother.set(""),
        self.var_post.set(""),
        self.var_mobile.set(""),
        self.var_email.set(""),
        self.var_id_proof.set(""),
        self.var_id_number.set(""),
        self.var_address.set("")
        y=random.randint(1000,9999)
        self.var_ref.set(str(y))

    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from customer where " + str(self.search_var.get()) + " LIKE '%" + str(self.text_search_var.get()) + "%'")
        
        
        row=my_cursor.fetchall()
        if len(row)!=0:
            self.cust_details_table.delete(*self.cust_details_table.get_children())
            for i in row:
                self.cust_details_table.insert("",END,values=i)
            conn.commit()
        conn.close()
        




if __name__ == "__main__":
    root=Tk()
    obj=Customer_window(root)
    root.mainloop()