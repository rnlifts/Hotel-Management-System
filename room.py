import random
from datetime import datetime
from time import strftime
from tkinter import *
from tkinter import messagebox, ttk

import mysql.connector
from PIL import Image, ImageTk


class Room_booking:       
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel management system")
        self.root.geometry("1295x550+230+220")


        #......variables...............
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_nooffday=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()


        
        #.............title...............
        lbl_title=Label(self.root,text="Room Booking Section",font=("time new roman",18,"bold"),bg="#654321",fg="#FFFDD0",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height='85')


        #.........LOGO.................
        img2=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\Component 1.png")
        img2=img2.resize((230,140),Image.ANTIALIAS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=4,y=8,width=180,height=70)

        #.........Side Label Frame...................
        labelframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer details",padx=2,font=("times new roman",12,"bold"))
        labelframe.place(x=5,y=85,width=425,height=490)
        #..........Labels and Entry Fields...............

        #cust Contact
        cust_contact_lbl=Label(labelframe,bd=2,text="Customer contact",font=("arial",12,"bold"),padx=2,pady=6)
        cust_contact_lbl.grid(row=1,column=0,sticky="W")
        entry_contact=ttk.Entry(labelframe,textvariable=self.var_contact,width=18,font=("arial",12,))
        entry_contact.grid(row=1,column=1)

        #Check_in Date
        checkin_date_lbl=Label(labelframe,bd=2,text="Check_in",font=("arial",12,"bold"),padx=2,pady=6)
        checkin_date_lbl.grid(row=2,column=0,sticky="W")
        check_in_date=ttk.Entry(labelframe,textvariable=self.var_checkin,width=22,font=("arial",12,))
        check_in_date.grid(row=2,column=1)

        #Checl_out_date
        chechout_date=Label(labelframe,bd=2,text="Check_out",font=("arial",12,"bold"),padx=2,pady=6)
        chechout_date.grid(row=3,column=0,sticky="W")
        check_out_date=ttk.Entry(labelframe,textvariable=self.var_checkout,width=22,font=("arial",12))
        check_out_date.grid(row=3,column=1)

        #Room_type
        cust_roomtype_lbl=Label(labelframe,bd=2,text="Room type",font=("arial",12,"bold"),padx=2,pady=6)
        cust_roomtype_lbl.grid(row=4,column=0,sticky="W")
        combo_room_type=ttk.Combobox(labelframe,font=("arial",12,),width=20,textvariable=self.var_roomtype,state="readonly")
        combo_room_type["value"]=("single","couple","family")
        combo_room_type.current(0)
        combo_room_type.grid(row=4,column=1)
        

        #Available room
        available_room=Label(labelframe,bd=2,text="Available Room",font=("arial",12,"bold"),padx=2,pady=6)
        available_room.grid(row=5,column=0,sticky="W")
        availableroom=ttk.Entry(labelframe,width=22,textvariable=self.var_roomavailable,font=("arial",12,))
        availableroom.grid(row=5,column=1)

        #meal
        meal=Label(labelframe,bd=2,text="No.of meal",font=("arial",12,"bold"),padx=2,pady=6)
        meal.grid(row=6,column=0,sticky="W")
        meal_e=ttk.Entry(labelframe,width=22,textvariable=self.var_meal,font=("arial",12,))
        meal_e.grid(row=6,column=1)

        #Days
        no_days=Label(labelframe,bd=2,text="No.of days",font=("arial",12,"bold"),padx=2,pady=6)
        no_days.grid(row=7,column=0,sticky="W")
        noof_days=ttk.Entry(labelframe,width=22,textvariable=self.var_nooffday,font=("arial",12,),state="readonly")
        noof_days.grid(row=7,column=1)

        #pad tax
        tax=Label(labelframe,bd=2,text="Paid Tax",font=("arial",12,"bold"),padx=2,pady=6)
        tax.grid(row=8,column=0,sticky="W")
        paid_tax=ttk.Entry(labelframe,width=22,textvariable=self.var_paidtax,font=("arial",12,),state="readonly")
        paid_tax.grid(row=8,column=1)
        
         #pad tax
        sub=Label(labelframe,bd=2,text="Sub Total",font=("arial",12,"bold"),padx=2,pady=6)
        sub.grid(row=9,column=0,sticky="W")
        sub_total=ttk.Entry(labelframe,width=22,textvariable=self.var_actualtotal,font=("arial",12,),state="readonly")
        sub_total.grid(row=9,column=1)

        #TOTAL.
        total=Label(labelframe,bd=2,text="Total",font=("arial",12,"bold"),padx=2,pady=6)
        total.grid(row=10,column=0,sticky="W")
        total_e=ttk.Entry(labelframe,width=22,textvariable=self.var_total,font=("arial",12,),state="readonly")
        total_e.grid(row=10,column=1)
        
        #fetch button
        fetch_btn=Button(labelframe,command=self.fetch_contact,text="Fetch data",font=("arial",8),bg="#654321",fg="#FFFDD0",width=8)
        fetch_btn.place(x=350,y=5)

        #bill butoonm
        bill_btn=Button(labelframe,command=self.total,text="Bill",font=("arial",8),bg="#654321",fg="#FFFDD0",width=8)
        bill_btn.grid(row=11,column=0,sticky='W',padx=2)

         #....................BUTTONS...............................
        button_frame=Frame(labelframe,bd=2,relief=RIDGE,pady=2)
        button_frame.place(x=0,y=385,width=400,height=40)

        first_btn=Button(button_frame,text="ADD",command=self.add_data,font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        first_btn.grid(row=0,column=0,padx=1)

        second_btn=Button(button_frame,command=self.update_data,text="UPDATE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        second_btn.grid(row=0,column=1,padx=1)

        third_btn=Button(button_frame,command=self.delete_data,text="DELETE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        third_btn.grid(row=0,column=2,padx=1)

        fourth_btn=Button(button_frame,command=self.reset,text="RESET",font=("arial",12),bg="#654321",fg="#FFFDD0",width=15)
        fourth_btn.grid(row=0,column=3,padx=1)

        #..............table frame......................
        table=LabelFrame(self.root,bd=2,relief=RIDGE,text="View Details And services",font=("arial",12,"bold"),padx=2)
        table.place(x=435,y=300,width=852,height=245)

        ##........search bar......................
        search_bar=Label(table,bd=2,text="Search by:",font=("arial",10,"bold"),bg="red",fg="white")
        search_bar.grid(row=0,column=0,sticky="W")

        self.search_var=StringVar()
        combo_search=ttk.Combobox(table,font=("arial",12,),textvariable=self.search_var,width=20,state="readonly")
        combo_search["value"]=("contact","roomavailable")
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=2)

        self.text_search_var=StringVar()
        entry_search=ttk.Entry(table,font=("arial",13,),textvariable=self.text_search_var,width=20)
        entry_search.grid(row=0,column=2)

        search_btn=Button(table,text="Search",command=self.search,font=("arial",10),bg="#654321",fg="#FFFDD0",width=8)
        search_btn.grid(row=0,column=3,padx=3)

        show_btn=Button(table,command=self.fetch_data,text="Show All",font=("arial",10),bg="#654321",fg="#FFFDD0",width=8)
        show_btn.grid(row=0,column=4,padx=3)

        
        img3=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\hotel 1.png")
        img3=img3.resize((350,200),Image.ANTIALIAS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        lblimg=Label(self.root,image=self.photoimg3,bd=0,relief=RIDGE)
        lblimg.place(x=930,y=100,width=350,height=200)


        ##..........DAta TAble...................
        data_details=Frame(table,bd=2,relief=RIDGE)
        data_details.place(x=0,y=30,height=200,width=852)

        x_scroll=ttk.Scrollbar(data_details,orient=HORIZONTAL)
        y_scroll=ttk.Scrollbar(data_details,orient=VERTICAL)

        self.data_table=ttk.Treeview(data_details,columns=("contact","checkin","checkout","roomavailable","roomtype","meal","noofday"),xscrollcommand=x_scroll.set,yscrollcommand=y_scroll.set)
        x_scroll.pack(side=BOTTOM,fill=X)
        y_scroll.pack(side=RIGHT,fill=Y)

        x_scroll.config(command=self.data_table.xview)
        y_scroll.config(command=self.data_table.yview)

        self.data_table.heading("contact",text="Contact")
        self.data_table.heading("checkin",text="CheckIn")
        self.data_table.heading("checkout",text="CheckOut")
        self.data_table.heading("roomavailable",text="Room available")
        self.data_table.heading("roomtype",text="Room type")
        self.data_table.heading("meal",text="Meal")
        self.data_table.heading("noofday",text="No. of Days")


        
        self.data_table["show"]="headings"
        self.data_table.pack(fill=BOTH, expand=1)
        # self.data_table.bind("<ButtonRelease-1>",self.get_cursor)


        self.data_table.column("contact",width=20)
        self.data_table.column("checkin",width=20)
        self.data_table.column("checkout",width=20)
        self.data_table.column("roomtype",width=20)
        self.data_table.column("roomavailable",width=20)
        self.data_table.column("meal",width=20)
        self.data_table.column("noofday",width=20)
        self.data_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()


    def add_data(self):
        if self.var_contact.get()=="" or self.var_checkin.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("INSERT INTO room VALUES(%s, %s, %s, %s, %s, %s, %s)",
                        (
                            self.var_contact.get(),
                            self.var_checkin.get(),
                            self.var_checkout.get(),
                            self.var_roomavailable.get(),
                            self.var_roomtype.get(),
                            self.var_meal.get(),
                            self.var_nooffday.get(),
                        )
                )
                conn.commit()
                conn.close()
                messagebox.showinfo("Sucess","Sucess,Data Added",parent=self.root)
                self.fetch_data()
                
            except Exception as es:
                 messagebox.showwarning("Warning",f"some thing went wrong:{str(es)}",parent=self.root)
    
    def update_data(self):
        if self.var_contact.get()=="" or self.var_checkin.get()=="":
            messagebox.showerror("Error","All fields are required")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("update room set checkin=%s,checkout=%s,roomavailable=%s,roomtype=%s,meal=%s,noofdays=%s where contact=%s",(
                            
                            self.var_checkin.get(),
                            self.var_checkout.get(),
                            self.var_roomavailable.get(),
                            self.var_roomtype.get(),
                            self.var_meal.get(),
                            self.var_nooffday.get(),
                            self.var_contact.get(),

            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Sucess","Updated",parent=self.root)

              
    

    def get_cursor(self,event=""):
        cursor_row=self.data_table.focus()
        content=self.data_table.item(cursor_row)
        row=content["values"]

        self.var_contact.set(row[0])
        self.var_checkin.set(row[1])
        self.var_checkout.set(row[2])
        self.var_roomavailable.set(row[3])
        self.var_roomtype.set(row[4])
        self.var_meal.set(row[5])
        self.var_nooffday.set(row[6])
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")

    def delete_data(self):
        delete=messagebox.askyesno("Room Booking Section","Do you want to delete this data",parent=self.root)
        if delete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
            my_cursor=conn.cursor()
            query=("delete from room where contact=%s")
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)  
        else:
            if not delete:
                return
        conn.commit()
        self.fetch_data()
        messagebox.showinfo("Delete","Sucess")
        conn.close()    

    def reset(self):
        
        self.var_contact.set(""),
        self.var_checkin.set(""),
        self.var_checkout.set(""),
        self.var_roomavailable.set(""),
        
        self.var_meal.set(""),
        self.var_nooffday.set(""),
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")

        



    
    def fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)

        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
            my_cursor=conn.cursor()
            query=("select Name from customer where Mobile=%s")
            value=(self.var_contact.get(),)

            my_cursor.execute(query,value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("error","Number not found",parent=self.root)
            else:
                conn.commit()
                conn.close()

                fetch_frame=Frame(self.root,bd=2,relief=RIDGE,padx=2)
                fetch_frame.place(x=450,y=95,width=300,height=180)

                lblName=Label(fetch_frame,text="Name: ",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)

                lbl=Label(fetch_frame,text=row,font=("arial",12))
                lbl.place(x=90,y=0)

                #Gender...
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                query=("select Father from customer where Mobile=%s")
                value=(self.var_contact.get(),)

                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblName=Label(fetch_frame,text="Gender: ",font=("arial",12,"bold"))
                lblName.place(x=0,y=30)

                lbl=Label(fetch_frame,text=row,font=("arial",12))
                lbl.place(x=90,y=30)

                #Email...
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                query=("select Email from customer where Mobile=%s")
                value=(self.var_contact.get(),)

                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblName=Label(fetch_frame,text="Email: ",font=("arial",12,"bold"))
                lblName.place(x=0,y=60)

                lbl=Label(fetch_frame,text=row,font=("arial",12))
                lbl.place(x=90,y=60)

                #nationality
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)

                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblName=Label(fetch_frame,text="Nationality: ",font=("arial",12,"bold"))
                lblName.place(x=0,y=90)

                lbl=Label(fetch_frame,text=row,font=("arial",12))
                lbl.place(x=90,y=90)

                #adress
                conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
                my_cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblName=Label(fetch_frame,text="Adress: ",font=("arial",12,"bold"))
                lblName.place(x=0,y=120)

                lbl=Label(fetch_frame,text=row,font=("arial",12))
                lbl.place(x=90,y=120)


    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT * FROM room ")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.data_table.delete(*self.data_table.get_children())
            for i in rows:
                self.data_table.insert("",END,values=i)
                conn.commit()
            conn.close()

    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from room where " + str(self.search_var.get()) + " LIKE '%" + str(self.text_search_var.get()) + "%'")

        row=my_cursor.fetchall()
        if len(row)!=0:
            self.data_table.delete(*self.data_table.get_children())
            for i in row:
                self.data_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    def total(self):
        indate=self.var_checkin.get()
        outdate=self.var_checkout.get()
        indate=datetime.strptime(indate,"%d/%m/%Y")
        outdate=datetime.strptime(outdate,"%d/%m/%Y")
        self.var_nooffday.set(abs(outdate-indate).days)

        n_days=int(self.var_nooffday.get())
        price_for_oneday=1200
        price_for_n_days=1200*n_days

        n_meal=int(self.var_meal.get())
        price_one_meal=500
        price_n_meal=price_one_meal*n_meal

        sub_total=price_for_n_days + price_n_meal
        rs="Rs."
        self.var_actualtotal.set(f"{rs} {sub_total}")

        if n_meal < 4:
            tax_on_meal=float(0.05*price_n_meal)
            rs="Rs."
            self.var_paidtax.set(f"{rs} {tax_on_meal}")
        elif n_meal >4 and n_meal <28:
            tax_on_meal=float(0.08*price_n_meal)
            rs="Rs."
            self.var_paidtax.set(f"{rs} {tax_on_meal}")
        else:
            tax_on_meal=float(0.1*price_n_meal)
            rs="Rs."
            self.var_paidtax.set(f"{rs} {tax_on_meal}")

        grand_total=sub_total + tax_on_meal
        rs="Rs."
        self.var_total.set(f"{rs} {grand_total}")



        

    
    
if __name__ == "__main__":
    root=Tk()
    obj=Room_booking(root)
    root.mainloop()