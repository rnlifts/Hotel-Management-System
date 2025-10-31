from tkinter import *

import speech_recognition as sr
from PIL import Image, ImageTk

from customer import Customer_window
from room import Room_booking


class HotelmanagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel management system")
        self.root.geometry("1550x800+0+0")

        # .............TOP IMAGE.............................
        img1=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\hoteltop2 1.png")
        img1=img1.resize((1550,140),Image.ANTIALIAS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        lblimg=Label(self.root,image=self.photoimg1,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=1550,height=140)
        #...............LOGO...................................


        img2=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\Component 1.png")
        img2=img2.resize((230,140),Image.ANTIALIAS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=230,height=140)

        #..................TITLE.................

        lbl_title=Label(self.root,text="HOTEL MANAGEMENT SYSTEM",font=("time new roman",40,"bold"),bg="#654321",fg="#FFFDD0",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=140,width=1550,height='50')

        #...............MAIN FRAME...........
        main_frame=Frame(self.root,bd=4,relief=RIDGE)
        main_frame.place(x=0,y=190,width=1550,height=620)

        #............MENU...........
        lbl_menu=Label(main_frame,text="Menu",font=("time new roman",22,"bold"),bg="#654321",fg="#FFFDD0",bd=4,relief=RIDGE)
        lbl_menu.place(x=0,y=0,width=230)

        #...........Button FRame..............
        btn_frame=Frame(main_frame,bd=4,relief=RIDGE)
        btn_frame.place(x=0,y=45,width=228,height=190)

        cust_btn=Button(btn_frame,text="CUSTOMER",command=self.cust_details,font=("times new roman",14,"bold"),bg="#654321",fg="gold",bd=1,width=22,cursor="hand2")
        cust_btn.grid(row=0,column=0)

        room_btn=Button(btn_frame,text="ROOM",command=self.room_details,font=("times new roman",14,"bold"),bg="#654321",fg="gold",bd=1,width=22,cursor="hand2")
        room_btn.grid(row=1,column=0)

        details_btn=Button(btn_frame,text="DETAILS",font=("times new roman",14,"bold"),bg="#654321",fg="gold",bd=1,width=22,cursor="hand2")
        details_btn.grid(row=2,column=0)

        report_btn=Button(btn_frame,text="REPORT",font=("times new roman",14,"bold"),bg="#654321",fg="gold",bd=1,width=22,cursor="hand2")
        report_btn.grid(row=3,column=0)

        logout_btn=Button(btn_frame,text="LOGOUT",font=("times new roman",14,"bold"),bg="#654321",fg="gold",bd=1,width=22,cursor="hand2")
        logout_btn.grid(row=4,column=0)

        #................right side image.........
        img3=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\img3.jpg")
        img3=img3.resize((1310,590),Image.ANTIALIAS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        lblimg1=Label(main_frame,image=self.photoimg3,bd=4,relief=RIDGE)
        lblimg1.place(x=225,y=0,width=1310,height=590)

        #..............DOWN IMAGE.................

        img4=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\food.jpg")
        img4=img4.resize((230,210),Image.ANTIALIAS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        lblimg4=Label(main_frame,image=self.photoimg4,bd=4,relief=RIDGE)
        lblimg4.place(x=0,y=225,width=230,height=230)

        img5=Image.open(r"C:\Users\user\Desktop\Aryans_first_project\hotel\room.webp")
        img5=img5.resize((230,190),Image.ANTIALIAS)
        self.photoimg5=ImageTk.PhotoImage(img5)

        lblimg5=Label(main_frame,image=self.photoimg5,bd=4,relief=RIDGE)
        lblimg5.place(x=0,y=425,width=230,height=190)


    def cust_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Customer_window(self.new_window)


    def room_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Room_booking(self.new_window)

    


if __name__ == "__main__":
    root=Tk()
    obj=HotelmanagementSystem(root)
    root.mainloop()


