from tkinter import *
from PIL import Image,ImageTk 
from tkinter import ttk
import mysql.connector
import random
from time import strftime
from datetime import datetime
from tkinter import messagebox

  
class Details:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel management system")
        self.root.geometry("1295x550+230+220")

     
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
        labelframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="New Room ADD",padx=2,font=("times new roman",12,"bold"))
        labelframe.place(x=5,y=85,width=425,height=300)

        floor=Label(labelframe,bd=2,text="Floor",font=("arial",12,"bold"),padx=2,pady=6)
        floor.grid(row=1,column=0,sticky="W")
        floor_no=ttk.Entry(labelframe,width=18,font=("arial",12,))
        floor_no.grid(row=1,column=1)

        Roomtype=Label(labelframe,bd=2,text="Room No",font=("arial",12,"bold"),padx=2,pady=6)
        Roomtype.grid(row=2,column=0,sticky="W")
        room=ttk.Entry(labelframe,width=18,font=("arial",12,))
        room.grid(row=2,column=1)

        ram=Label(labelframe,bd=2,text="Floor Type",font=("arial",12,"bold"),padx=2,pady=6)
        ram.grid(row=1,column=0,sticky="W")
        ram_type=ttk.Entry(labelframe,width=18,font=("arial",12,))
        ram_type.grid(row=1,column=1)


        
        
        button_frame=Frame(labelframe,bd=2,relief=RIDGE,pady=2)
        button_frame.place(x=0,y=200,width=400,height=40)

        first_btn=Button(button_frame,text="ADD",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        first_btn.grid(row=0,column=0,padx=1)

        second_btn=Button(button_frame,text="UPDATE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        second_btn.grid(row=0,column=1,padx=1)

        third_btn=Button(button_frame,text="DELETE",font=("arial",12),bg="#654321",fg="#FFFDD0",width=8)
        third_btn.grid(row=0,column=2,padx=1)

        fourth_btn=Button(button_frame,text="RESET",font=("arial",12),bg="#654321",fg="#FFFDD0",width=15)
        fourth_btn.grid(row=0,column=3,padx=1)

        #.......................table frame................................
        labelframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="Show room Details",padx=2,font=("times new roman",12,"bold"))
        labelframe.place(x=500,y=85,width=600,height=300)


if __name__ == "__main__":
    root=Tk()
    obj=Details(root)
    root.mainloop()
