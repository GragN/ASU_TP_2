# Реверсивная схема управления асинхронным двигателем

# Импорт модулей
from datetime import datetime
from tkinter import *
from tkinter import ttk
from random import *

# Базовое полотно
root = Tk()
root.title("Приложение")
root.geometry("1600x900+50+50")
label = Label(text="Реверсивная схема управления асинхронным двигателем.")
label.pack()
root.resizable(False, False)

# Отрисовка схемы
canvas = Canvas(background="white", width=1800, height=600)
canvas.pack(anchor=NE)
canvas_messages = Canvas(background="gray", width=1800, height=200)
canvas_messages.pack(anchor=NE)

rpx =750 # относительное положение
rpy = 50

canvas.create_line(0+rpx, 0+rpy, 0+rpx, 0+rpy, width=3)

canvas.create_oval(-10+rpx, -20+rpy, 10+rpx, 0+rpy, fill="black")
canvas.create_oval(40+rpx, -20+rpy, 60+rpx, 0+rpy, fill="black")
canvas.create_oval(90+rpx, -20+rpy, 110+rpx, 0+rpy, fill="black")

canvas.create_line(0+rpx, 0+rpy, 0+rpx, 20+rpy, width=3)
canvas.create_line(50+rpx, 0+rpy, 50+rpx, 20+rpy, width=3)
canvas.create_line(100+rpx, 0+rpy, 100+rpx, 20+rpy, width=3)

line_QF1 = canvas.create_line(-20+rpx, 20+rpy, 0+rpx, 60+rpy, width=3, fill="red")
line_QF2 = canvas.create_line(30+rpx, 20+rpy, 50+rpx, 60+rpy, width=3, fill="red")
line_QF3 = canvas.create_line(80+rpx, 20+rpy, 100+rpx, 60+rpy, width=3, fill="red")
line_QF4 = canvas.create_line(0+rpx, 20+rpy, 0+rpx, 60+rpy, width=7, fill="")
line_QF5 = canvas.create_line(50+rpx, 20+rpy, 50+rpx, 60+rpy, width=7, fill="")
line_QF6 = canvas.create_line(100+rpx, 20+rpy, 100+rpx, 60+rpy, width=7, fill="")
lines_QF = [line_QF1, line_QF2, line_QF3, line_QF4, line_QF5, line_QF6]

canvas.create_line(0+rpx, 60+rpy, 0+rpx, 210+rpy, width=3)
canvas.create_line(50+rpx, 60+rpy, 50+rpx, 210+rpy, width=3)
canvas.create_line(100+rpx, 60+rpy, 100+rpx, 210+rpy, width=3)

canvas.create_oval(15+rpx, 425+rpy, 85+rpx, 495+rpy, width=3, fill="")
oval_engine = canvas.create_oval(20+rpx, 430+rpy, 80+rpx, 490+rpy, width=3, fill="gray")

canvas.create_line(0+rpx, 425+rpy, 25+rpx, 435+rpy, width=3)
canvas.create_line(100+rpx, 425+rpy, 75+rpx, 435+rpy, width=3)

canvas.create_line(0+rpx, 250+rpy, 0+rpx, 425+rpy, width=3)
canvas.create_line(50+rpx, 250+rpy, 50+rpx, 425+rpy, width=3)
canvas.create_line(100+rpx, 250+rpy, 100+rpx, 425+rpy, width=3)

line_triple_KM11 = canvas.create_line(-20+rpx, 210+rpy, 0+rpx, 250+rpy, width=3, fill="red")
line_triple_KM12 = canvas.create_line(30+rpx, 210+rpy, 50+rpx, 250+rpy, width=3, fill="red")
line_triple_KM13 = canvas.create_line(80+rpx, 210+rpy, 100+rpx, 250+rpy, width=3, fill="red")
line_triple_KM14 = canvas.create_line(-20+20+rpx, 210+rpy, 0+rpx, 250+rpy, width=7, fill="")
line_triple_KM15 = canvas.create_line(30+20+rpx, 210+rpy, 50+rpx, 250+rpy, width=7, fill="")
line_triple_KM16 = canvas.create_line(80+20+rpx, 210+rpy, 100+rpx, 250+rpy, width=7, fill="")
lines_triple_KM1 = [line_triple_KM11, line_triple_KM12, line_triple_KM13, line_triple_KM14, line_triple_KM15, line_triple_KM16]

line_triple_KM21 = canvas.create_line(-20-170+rpx, 210+rpy, 0-170+rpx, 250+rpy, width=3, fill="red")
line_triple_KM22 = canvas.create_line(30-170+rpx, 210+rpy, 50-170+rpx, 250+rpy, width=3, fill="red")
line_triple_KM23 = canvas.create_line(80-170+rpx, 210+rpy, 100-170+rpx, 250+rpy, width=3, fill="red")
line_triple_KM24 = canvas.create_line(-20-170+20+rpx, 210+rpy, 0-170+rpx, 250+rpy, width=7, fill="")
line_triple_KM25 = canvas.create_line(30-170+20+rpx, 210+rpy, 50-170+rpx, 250+rpy, width=7, fill="")
line_triple_KM26 = canvas.create_line(80-170+20+rpx, 210+rpy, 100-170+rpx, 250+rpy, width=7, fill="")
lines_triple_KM2 = [line_triple_KM21, line_triple_KM22, line_triple_KM23, line_triple_KM24, line_triple_KM25, line_triple_KM26]

canvas.create_line(0-170+rpx, 310+rpy, 0-170+rpx, 250+rpy, width=3)
canvas.create_line(50-170+rpx, 290+rpy, 50-170+rpx, 250+rpy, width=3)
canvas.create_line(100-170+rpx, 270+rpy, 100-170+rpx, 250+rpy, width=3)

canvas.create_line(100-170+rpx, 270+rpy, 100+rpx, 270+rpy, width=3)
canvas.create_line(50-170+rpx, 290+rpy, 50+rpx, 290+rpy, width=3)
canvas.create_line(0-170+rpx, 310+rpy, 0+rpx, 310+rpy, width=3)

canvas.create_line(0-170+rpx, 310-100+rpy, 0-170+rpx, 250-120+rpy, width=3)
canvas.create_line(50-170+rpx, 290-80+rpy, 50-170+rpx, 250-100+rpy, width=3)
canvas.create_line(100-170+rpx, 270-60+rpy, 100-170+rpx, 250-80+rpy, width=3)

canvas.create_line(0-170+rpx, 130+rpy, 730+rpx, 130+rpy, width=3) 
canvas.create_line(50-170+rpx, 150+rpy, 230+rpx, 150+rpy, width=3)
canvas.create_line(100-170+rpx, 170+rpy, 0+rpx, 170+rpy, width=3)

canvas.create_line(230+rpx, 150+rpy, 230+rpx, 250+rpy, width=3)

canvas.create_rectangle(85+130+rpx, 100+70+rpy, 115+130+rpx, 160+70+rpy, outline="black", width=3)

canvas.create_line(230+rpx, 250+rpy, 260+rpx, 250+rpy, width=3)
line_SB31 = canvas.create_line(260+rpx, 250+rpy, 320+rpx, 270+rpy, width=3, fill="green")
line_SB32 = canvas.create_line(260+rpx, 250+rpy, 310+rpx, 290+rpy, width=3, fill="")
canvas.create_line(310+rpx, 250+rpy, 310+rpx, 280+rpy, width=3)
canvas.create_line(310+rpx, 250+rpy, 340+rpx, 250+rpy, width=3)

canvas.create_line(230+110+rpx, 250+rpy, 260+110+rpx, 250+rpy, width=3)
line_SB11 = canvas.create_line(260+110+rpx, 250+rpy, 320+100+rpx, 230+rpy, width=3, fill="red")
line_SB12 = canvas.create_line(260+110+rpx, 250+rpy, 320+100+rpx, 250+rpy, width=3, fill="")
canvas.create_line(310+110+rpx, 250+rpy, 340+110+rpx, 250+rpy, width=3)

canvas.create_line(230+110+rpx, 250+75+rpy, 260+110+rpx, 250+75+rpy, width=3)
line_KM111 = canvas.create_line(260+110+rpx, 250+75+rpy, 320+100+rpx, 230+75+rpy, width=3, fill="red")
line_KM112 = canvas.create_line(260+110+rpx, 250+75+rpy, 320+100+rpx, 230+75+20+rpy, width=3, fill="")
canvas.create_line(310+110+rpx, 250+75+rpy, 340+110+rpx, 250+75+rpy, width=3)

canvas.create_line(230+110+rpx, 250+150+rpy, 260+110+rpx, 250+150+rpy, width=3)
line_SB21 = canvas.create_line(260+110+rpx, 250+150+rpy, 320+100+rpx, 230+150+rpy, width=3, fill="red")
line_SB22 = canvas.create_line(260+110+rpx, 250+150+rpy, 320+100+rpx, 230+170+rpy, width=3, fill="")
canvas.create_line(310+110+rpx, 250+150+rpy, 340+110+rpx, 250+150+rpy, width=3)

canvas.create_line(230+110+rpx, 250+225+rpy, 260+110+rpx, 250+225+rpy, width=3)
line_KM211 = canvas.create_line(260+110+rpx, 250+225+rpy, 320+100+rpx, 230+225+rpy, width=3, fill="red")
line_KM212 = canvas.create_line(260+110+rpx, 250+225+rpy, 320+100+rpx, 230+225+20+rpy, width=3, fill="")
canvas.create_line(310+110+rpx, 250+225+rpy, 340+110+rpx, 250+225+rpy, width=3)

canvas.create_line(230+110+rpx, 250+rpy, 230+110+rpx, 475+rpy, width=3)

canvas.create_line(450+rpx, 250+150+rpy, 450+rpx, 325+150+rpy, width=3)
canvas.create_line(450+rpx, 250+rpy, 450+rpx, 325+rpy, width=3)

canvas.create_line(230+220+rpx, 250+rpy, 260+220+rpx, 250+rpy, width=3)
line_KM221 = canvas.create_line(260+220+rpx, 250+rpy, 320+220+rpx, 270+rpy, width=3, fill="green")
line_KM222 = canvas.create_line(260+220+rpx, 250+rpy, 320+220-10+rpx, 270+20+rpy, width=3, fill="")
canvas.create_line(310+220+rpx, 250+rpy, 310+220+rpx, 280+rpy, width=3)
canvas.create_line(310+220+rpx, 250+rpy, 340+220+rpx, 250+rpy, width=3)

canvas.create_line(230+220+rpx, 430+rpy, 260+220+rpx, 430+rpy, width=3)
line_KM121 = canvas.create_line(260+220+rpx, 250+180+rpy, 320+220+rpx, 270+180+rpy, width=3, fill="green")
line_KM122 = canvas.create_line(260+220+rpx, 250+180+rpy, 320+220-10+rpx, 270+180+20+rpy, width=3, fill="")
canvas.create_line(310+220+rpx, 250+180+rpy, 310+220+rpx, 280+180+rpy, width=3)
canvas.create_line(310+220+rpx, 250+180+rpy, 340+220+rpx, 250+180+rpy, width=3)

canvas.create_line(310+280+rpx, 250+rpy, 340+280+rpx, 250+rpy, width=3)
canvas.create_line(310+280+rpx, 250+180+rpy, 340+280+rpx, 250+180+rpy, width=3)

canvas.create_line(230+390+rpx, 250+rpy, 230+390+rpx, 430+rpy, width=3)

canvas.create_line(230+390+rpx, 250+100+rpy, 260+390+rpx, 250+100+rpy, width=3)
line_KK1 = canvas.create_line(260+390+rpx, 250+100+rpy, 320+390+rpx, 270+100+rpy, width=3, fill="green")
line_KK2 = canvas.create_line(260+390+rpx, 250+100+rpy, 320+390-10+rpx, 270+120+rpy, width=3, fill="")
canvas.create_line(310+390+rpx, 250+100+rpy, 310+390+rpx, 280+100+rpy, width=3)
canvas.create_line(310+390+rpx, 250+100+rpy, 340+390+rpx, 250+100+rpy, width=3)

canvas.create_line(230+500+rpx, 130+rpy, 230+500+rpx, 350+rpy, width=3)

canvas.create_rectangle(85+130+345+155+rpx, 100+70+50+rpy, 115+130+345+155+rpx, 160+70+50+rpy, outline="black", width=3)

rectangle_KM11 = canvas.create_rectangle(85+130+345+rpx, 100+70+50+rpy, 115+130+345+rpx, 160+70+50+rpy, outline="black", width=3, fill="")
rectangle_KM12 = canvas.create_rectangle(85+130+345+rpx, 100+70+50+rpy, 115+130+345+rpx, 160+70+50+rpy, outline="black", width=3, fill="")

rectangle_KM21 = canvas.create_rectangle(85+130+345+rpx, 100+70+50+180+rpy, 115+130+345+rpx, 160+70+50+180+rpy, outline="black", width=3, fill="")
rectangle_KM22 = canvas.create_rectangle(85+130+345+rpx, 100+70+50+180+rpy, 115+130+345+rpx, 160+70+50+180+rpy, outline="black", width=3, fill="")

rectangle_KK1 = canvas.create_rectangle(-15+rpx, 370+rpy, 15+rpx, 400+rpy, outline="black", width=3, fill="green")
rectangle_KK2 = canvas.create_rectangle(85+rpx, 370+rpy, 115+rpx, 400+rpy, outline="black", width=3, fill="green")

canvas.create_line(140+rpx, 280+150+rpy, 140+rpx, 350+150+rpy, width=5, arrow=FIRST, fill="")
canvas.create_line(140+rpx, 280+150+rpy, 140+rpx, 350+150+rpy, width=5, arrow=LAST, fill="")

rpx1 = 30
rpy1 = 80
Elem1 = canvas.create_oval(0+rpx1, 0+rpy1, 30+rpx1, 30+rpy1, width=3, fill="green")
Elem2 = canvas.create_oval(0+rpx1, 40+rpy1, 30+rpx1, 70+rpy1, width=3, fill="yellow")
Elem3 = canvas.create_oval(0+rpx1, 80+rpy1, 30+rpx1, 110+rpy1, width=3, fill="violet")
Elem4 = canvas.create_oval(0+rpx1, 120+rpy1, 30+rpx1, 150+rpy1, width=3, fill="gray")
Elem1_text = ttk.Label(text="Разгон двигателя, нормальный режим", background="white", font=20)
canvas.create_window(50+rpx1, 0+rpy1, anchor=NW, window=Elem1_text, width=500, height=30)
Elem2_text = ttk.Label(text="Торможение двигателя", background="white", font=20)
canvas.create_window(50+rpx1, 40+rpy1, anchor=NW, window=Elem2_text, width=500, height=30)
Elem3_text = ttk.Label(text="Работа двигателя по инерции", background="white", font=20)
canvas.create_window(50+rpx1, 80+rpy1, anchor=NW, window=Elem3_text, width=500, height=30)
Elem4_text = ttk.Label(text="Двигатель остановлен, питания нет", background="white", font=20)
canvas.create_window(50+rpx1, 120+rpy1, anchor=NW, window=Elem4_text, width=500, height=30)

Label_KM1 = ttk.Label(text="KM1", font=("Arial", 16), background="white")
canvas.create_window(rpx+120, rpy+220, anchor=NW, window=Label_KM1, width=50, height=25)
Label_KM2 = ttk.Label(text="KM2", font=("Arial", 16), background="white")
canvas.create_window(rpx-250, rpy+220, anchor=NW, window=Label_KM2, width=50, height=25)
Label_KK1 = ttk.Label(text="KK", font=("Arial", 16), background="white")
canvas.create_window(rpx-70, rpy+370, anchor=NW, window=Label_KK1, width=50, height=25)
Label_QF = ttk.Label(text="QF", font=("Arial", 16), background="white")
canvas.create_window(rpx-70, rpy+20, anchor=NW, window=Label_QF, width=50, height=25)
Label_FU1 = ttk.Label(text="FU", font=("Arial", 16), background="white")
canvas.create_window(rpx+250, rpy+190, anchor=NW, window=Label_FU1, width=50, height=25)
Label_FU2 = ttk.Label(text="FU", font=("Arial", 16), background="white")
canvas.create_window(rpx+750, rpy+240, anchor=NW, window=Label_FU2, width=50, height=25)
Label_SB1 = ttk.Label(text="SB1", font=("Arial", 16), background="white")
canvas.create_window(rpx+380, rpy+200, anchor=NW, window=Label_SB1, width=50, height=25)
Label_KM3 = ttk.Label(text="KM1", font=("Arial", 16), background="white")
canvas.create_window(rpx+380, rpy+270, anchor=NW, window=Label_KM3, width=50, height=25)
Label_SB2 = ttk.Label(text="SB2", font=("Arial", 16), background="white")
canvas.create_window(rpx+380, rpy+350, anchor=NW, window=Label_SB2, width=50, height=25)
Label_KM4 = ttk.Label(text="KM2", font=("Arial", 16), background="white")
canvas.create_window(rpx+380, rpy+425, anchor=NW, window=Label_KM4, width=50, height=25)
Label_KM5 = ttk.Label(text="KM2", font=("Arial", 16), background="white")
canvas.create_window(rpx+475, rpy+200, anchor=NW, window=Label_KM5, width=50, height=25)
Label_KM6 = ttk.Label(text="KM1", font=("Arial", 16), background="white")
canvas.create_window(rpx+475, rpy+380, anchor=NW, window=Label_KM6, width=50, height=25)
Label_KM7 = ttk.Label(text="KM2", font=("Arial", 16), background="white")
canvas.create_window(rpx+550, rpy+360, anchor=NW, window=Label_KM7, width=50, height=25)
Label_KM8 = ttk.Label(text="KM1", font=("Arial", 16), background="white")
canvas.create_window(rpx+550, rpy+180, anchor=NW, window=Label_KM8, width=50, height=25)
Label_SB3 = ttk.Label(text="SB3", font=("Arial", 16), background="white")
canvas.create_window(rpx+230, rpy+270, anchor=NW, window=Label_SB3, width=50, height=25)
Label_KK2 = ttk.Label(text="KK", font=("Arial", 16), background="white")
canvas.create_window(rpx+650, rpy+320, anchor=NW, window=Label_KK2, width=50, height=25)
Label_M = ttk.Label(text="M", font=("Arial", 20), background="white")
canvas.create_window(rpx-30, rpy+450, anchor=NW, window=Label_M, width=30, height=30)

# Инициализация переменных
dict = {
    "messages_list":[], # для сообщений
    "btn_QF_counter":0,
    "btn_SB1_counter":0,
    "btn_SB2_counter":0,
    "btn_SB3_counter":0,
    "coil_KM1_counter":0,
    "KM11_counter":0,
    "KM12_counter":0,
    "triple_KM1_counter":0,
    "coil_KM2_counter":0,
    "KM21_counter":0,
    "KM22_counter":0,
    "triple_KM2_counter":0,
    "KK_counter":0,
    "double_KK_counter":0,
    "engine_counter":0,
    "engine_speed_counter":0,
    "direction_of_engine_speed":0,

    "btn_QF_counter_check":0,
    "btn_SB1_counter_check":0,
    "btn_SB2_counter_check":0,
    "btn_SB3_counter_check":0,
    "coil_KM1_counter_check":0,
    "KM11_counter_check":0,
    "KM12_counter_check":0,
    "triple_KM1_counter_check":0,
    "coil_KM2_counter_check":0,
    "KM21_counter_check":0,
    "KM22_counter_check":0,
    "triple_KM2_counter_check":0,
    "KK_counter_check":0,
    "double_KK_counter_check":0,
    "engine_counter_check":0,
}

# Тело кода
def period():
    global dict, messages, var_KK
    Logic_fun()
    coil_KM1_fun(), KM11_fun(), KM12_fun(), triple_KM1_fun(), coil_KM2_fun(), KM21_fun(), KM22_fun(), triple_KM2_fun(), engine_fun(), KK_fun()
    messages_fun()

    root.after(1000, period)
    print("period")

# Основная логика
def Logic_fun():
    global dict

    if (dict["btn_QF_counter"] and (not dict["btn_SB3_counter"]) and dict["btn_SB1_counter"] and (not dict["KM22_counter"]) and (not dict["KK_counter"])) == 1:
        dict["coil_KM1_counter"] = 1
    elif (dict["btn_QF_counter"] and (not dict["btn_SB3_counter"]) and dict["KM11_counter"] and (not dict["KM22_counter"]) and (not dict["KK_counter"])) == 1:
        dict["coil_KM1_counter"] = 1
    else:
        dict["coil_KM1_counter"] = 0

    if dict["coil_KM1_counter"] == 1:
        dict["KM11_counter"] = 1
        dict["KM12_counter"] = 1
        dict["triple_KM1_counter"] = 1
    elif dict["coil_KM1_counter"] == 0:
        dict["KM11_counter"] = 0
        dict["KM12_counter"] = 0
        dict["triple_KM1_counter"] = 0

    if (dict["btn_QF_counter"] and (not dict["btn_SB3_counter"]) and dict["btn_SB2_counter"] and (not dict["KM12_counter"]) and (not dict["KK_counter"])) == 1:
        dict["coil_KM2_counter"] = 1
    elif (dict["btn_QF_counter"] and (not dict["btn_SB3_counter"]) and dict["KM21_counter"] and (not dict["KM12_counter"]) and (not dict["KK_counter"])) == 1:
        dict["coil_KM2_counter"] = 1
    else:
        dict["coil_KM2_counter"] = 0

    if dict["coil_KM2_counter"] == 1:
        dict["KM21_counter"] = 1
        dict["KM22_counter"] = 1
        dict["triple_KM2_counter"] = 1
    elif dict["coil_KM2_counter"] == 0:
        dict["KM21_counter"] = 0
        dict["KM22_counter"] = 0
        dict["triple_KM2_counter"] = 0

    if (dict["triple_KM1_counter"] or dict["triple_KM2_counter"]) == 1:
        dict["engine_counter"] = 1
    else:
        dict["engine_counter"] = 0
        pass


def btn_QF_fun():
    global dict, messages
    if dict["btn_QF_counter"] == 0:
        dict["btn_QF_counter"] = 1
        for i in range(0, 3):
            canvas.itemconfigure(lines_QF[i], fill="")
            canvas.itemconfigure(lines_QF[i+3], fill="green")
    elif dict["btn_QF_counter"] == 1:
        dict["btn_QF_counter"] = 0
        for i in range(0, 3):
            canvas.itemconfigure(lines_QF[i], fill="red")
            canvas.itemconfigure(lines_QF[i+3], fill="")

    messages_fun()


def btn_SB1_fun():
    global dict, messages
    if dict["btn_SB1_counter"] == 0:
        dict["btn_SB1_counter"] = 1
        canvas.itemconfigure(line_SB11, fill="")
        canvas.itemconfigure(line_SB12, fill="green")
    elif dict["btn_SB1_counter"] == 1:
        dict["btn_SB1_counter"] = 0
        canvas.itemconfigure(line_SB11, fill="red")
        canvas.itemconfigure(line_SB12, fill="")
    messages_fun()


def btn_SB2_fun():
    global dict, messages
    if dict["btn_SB2_counter"] == 0:
        dict["btn_SB2_counter"] = 1
        canvas.itemconfigure(line_SB21, fill="")
        canvas.itemconfigure(line_SB22, fill="green")
    elif dict["btn_SB2_counter"] == 1:
        dict["btn_SB2_counter"] = 0
        canvas.itemconfigure(line_SB21, fill="red")
        canvas.itemconfigure(line_SB22, fill="")
    messages_fun()


def btn_SB3_fun():
    global dict, messages, btn_SB1_fun
    if dict["btn_SB3_counter"] == 0:
        dict["btn_SB3_counter"] = 1
        canvas.itemconfigure(line_SB31, fill="")
        canvas.itemconfigure(line_SB32, fill="red")
    elif dict["btn_SB3_counter"] == 1:
        dict["btn_SB3_counter"] = 0
        canvas.itemconfigure(line_SB31, fill="green")
        canvas.itemconfigure(line_SB32, fill="")
    messages_fun()


def coil_KM1_fun():
    global dict
    if dict["coil_KM1_counter"] == 1:
        canvas.itemconfigure(rectangle_KM11, fill="green")
        canvas.itemconfigure(rectangle_KM12, fill="")
    elif dict["coil_KM1_counter"] == 0:
        canvas.itemconfigure(rectangle_KM11, fill="")
        canvas.itemconfigure(rectangle_KM12, fill="")


def KM11_fun():
    if dict["KM11_counter"] == 1:
        canvas.itemconfigure(line_KM111, fill="")
        canvas.itemconfigure(line_KM112, fill="green")
    elif dict["KM11_counter"] == 0:
        canvas.itemconfigure(line_KM111, fill="red")
        canvas.itemconfigure(line_KM112, fill="")


def KM12_fun():
    if dict["KM12_counter"] == 1:
        canvas.itemconfigure(line_KM121, fill="")
        canvas.itemconfigure(line_KM122, fill="red")
    elif dict["KM12_counter"] == 0:
        canvas.itemconfigure(line_KM121, fill="green")
        canvas.itemconfigure(line_KM122, fill="")


def triple_KM1_fun():
    global dict
    if dict["triple_KM1_counter"] == 1:
        for i in range(0, 3):
            canvas.itemconfigure(lines_triple_KM1[i], fill="")
            canvas.itemconfigure(lines_triple_KM1[i+3], fill="green")
    elif dict["triple_KM1_counter"] == 0:
        for i in range(0, 3):
            canvas.itemconfigure(lines_triple_KM1[i], fill="red")
            canvas.itemconfigure(lines_triple_KM1[i+3], fill="")


def coil_KM2_fun():
    global dict
    if dict["coil_KM2_counter"] == 1:
        canvas.itemconfigure(rectangle_KM21, fill="green")
        canvas.itemconfigure(rectangle_KM22, fill="")
    elif dict["coil_KM2_counter"] == 0:
        canvas.itemconfigure(rectangle_KM21, fill="")
        canvas.itemconfigure(rectangle_KM22, fill="")


def KM21_fun():
    global dict
    if dict["KM21_counter"] == 1:
        canvas.itemconfigure(line_KM211, fill="")
        canvas.itemconfigure(line_KM212, fill="green")
    elif dict["KM21_counter"] == 0:
        canvas.itemconfigure(line_KM211, fill="red")
        canvas.itemconfigure(line_KM212, fill="")


def KM22_fun():
    global dict
    if dict["KM22_counter"] == 1:
        canvas.itemconfigure(line_KM221, fill="")
        canvas.itemconfigure(line_KM222, fill="red")
    elif dict["KM22_counter"] == 0:
        canvas.itemconfigure(line_KM221, fill="green")
        canvas.itemconfigure(line_KM222, fill="")


def triple_KM2_fun():
    global dict
    if dict["triple_KM2_counter"] == 1:
        for i in range(0, 3):
            canvas.itemconfigure(lines_triple_KM2[i], fill="")
            canvas.itemconfigure(lines_triple_KM2[i+3], fill="green")
    elif dict["triple_KM2_counter"] == 0:
        for i in range(0, 3):
            canvas.itemconfigure(lines_triple_KM2[i], fill="red")
            canvas.itemconfigure(lines_triple_KM2[i+3], fill="")


def engine_fun():
    global dict, var_ES
    if dict["engine_counter"] == 1:
        canvas.itemconfigure(oval_engine, fill="green")
        if (dict["coil_KM1_counter"] == 1) and (dict["engine_speed_counter"] > 0):
            canvas.itemconfigure(oval_engine, fill="green")
        elif (dict["coil_KM2_counter"] == 1) and (dict["engine_speed_counter"] < 0):
            canvas.itemconfigure(oval_engine, fill="green")
        elif (dict["coil_KM1_counter"] == 1) and (dict["engine_speed_counter"] < 0):
            canvas.itemconfigure(oval_engine, fill="yellow")
        elif (dict["coil_KM2_counter"] == 1) and (dict["engine_speed_counter"] > 0):
            canvas.itemconfigure(oval_engine, fill="yellow")

        if (dict["engine_speed_counter"] > 800) and (dict["coil_KM1_counter"] == 1):
            dict["engine_speed_counter"] = 900
            var_ES.set(dict["engine_speed_counter"])
        elif (dict["engine_speed_counter"] < -800) and (dict["coil_KM2_counter"] == 1):
            dict["engine_speed_counter"] = -900
            var_ES.set(dict["engine_speed_counter"])

        if (dict["coil_KM1_counter"] == 1) and dict["engine_speed_counter"] <= 800:
            dict["engine_speed_counter"] += (80 + randint(0, 20))
            var_ES.set(dict["engine_speed_counter"])
        elif (dict["coil_KM2_counter"] == 1) and dict["engine_speed_counter"] >= -800:
            dict["engine_speed_counter"] -= (80 + randint(0, 20))
            var_ES.set(dict["engine_speed_counter"])
    elif dict["engine_counter"] == 0:
        canvas.itemconfigure(oval_engine, fill="gray")
        if dict["engine_speed_counter"] != 0:
            canvas.itemconfigure(oval_engine, fill="violet")

        if (dict["engine_speed_counter"] > -21) and (dict["engine_speed_counter"] < 21):
            dict["engine_speed_counter"] = 0
            var_ES.set(dict["engine_speed_counter"])

        if dict["engine_speed_counter"] > 0:
            dict["engine_speed_counter"] -= 10 - randint(5, 10)
            var_ES.set(dict["engine_speed_counter"])
        elif dict["engine_speed_counter"] < 0:
            dict["engine_speed_counter"] += 10 + randint(5, 10)
            var_ES.set(dict["engine_speed_counter"])


def KK_fun():
    global dict, var_KK
    if var_KK.get() < 50:
        dict["KK_counter"] = 0
        canvas.itemconfigure(rectangle_KK1, fill="green")
        canvas.itemconfigure(rectangle_KK2, fill="green")
        canvas.itemconfigure(line_KK1, fill="green")
        canvas.itemconfigure(line_KK2, fill="")
    elif (var_KK.get() >= 50) and (var_KK.get() < 90):
        dict["KK_counter"] = 0
        canvas.itemconfigure(rectangle_KK1, fill="yellow")
        canvas.itemconfigure(rectangle_KK2, fill="yellow")
        canvas.itemconfigure(line_KK1, fill="green")
        canvas.itemconfigure(line_KK2, fill="")
    elif var_KK.get() >= 90:
        dict["KK_counter"] = 1
        canvas.itemconfigure(rectangle_KK1, fill="red")
        canvas.itemconfigure(rectangle_KK2, fill="red")
        canvas.itemconfigure(line_KK1, fill="")
        canvas.itemconfigure(line_KK2, fill="red")



def messages_fun():
    global dict, messages

    if dict["btn_QF_counter_check"] == dict["btn_QF_counter"]:
        pass
    else:
        if dict["btn_QF_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Замкнут выключатель QF")
            dict["btn_QF_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Разомкнут выключатель QF")
            dict["btn_QF_counter_check"] = 0

    if dict["btn_SB1_counter_check"] == dict["btn_SB1_counter"]:
        pass
    else:
        if dict["btn_SB1_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Нажата кнопка SB1")
            dict["btn_SB1_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Отжата кнопка SB1")
            dict["btn_SB1_counter_check"] = 0

    if dict["btn_SB2_counter_check"] == dict["btn_SB2_counter"]:
        pass
    else:
        if dict["btn_SB2_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Нажата кнопка SB2")
            dict["btn_SB2_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Отжата кнопка SB2")
            dict["btn_SB2_counter_check"] = 0

    if dict["btn_SB3_counter_check"] == dict["btn_SB3_counter"]:
        pass
    else:
        if dict["btn_SB3_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Нажата кнопка отключения SB3")
            dict["btn_SB3_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Отжата отключения кнопка SB3")
            dict["btn_SB3_counter_check"] = 0

    if dict["coil_KM1_counter_check"] == dict["coil_KM1_counter"]:
        pass
    else:
        if dict["coil_KM1_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Катушка KM1 получает питание")
            dict["coil_KM1_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Катушка KM1 не получает питание")
            dict["coil_KM1_counter_check"] = 0

    if dict["KM11_counter_check"] == dict["KM11_counter"]:
        pass
    else:
        if dict["KM11_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Кнопка SB1 шунтирована")
            dict["KM11_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Кнопка SB1 не шунтирована")
            dict["KM11_counter_check"] = 0

    if dict["coil_KM2_counter_check"] == dict["coil_KM2_counter"]:
        pass
    else:
        if dict["coil_KM2_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Катушка KM2 получает питание")
            dict["coil_KM2_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Катушка KM2 не получает питание")
            dict["coil_KM2_counter_check"] = 0

    if dict["KM21_counter_check"] == dict["KM21_counter"]:
        pass
    else:
        if dict["KM21_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Кнопка SB2 шунтирована")
            dict["KM21_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Кнопка SB2 не шунтирована")
            dict["KM21_counter_check"] = 0

    if dict["engine_counter_check"] == dict["engine_counter"]:
        pass
    else:
        if dict["engine_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Двигатель получает питание")
            dict["engine_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Двигатель отключен от питания")
            dict["engine_counter_check"] = 0

    if dict["KK_counter_check"] == dict["KK_counter"]:
        pass
    else:
        if dict["KK_counter"] == 1:
            messages.insert(0, f"{datetime.today().today()} - Блокировка, сработали тепловые реле")
            dict["KK_counter_check"] = 1
        else:
            messages.insert(0, f"{datetime.today().today()} - Тепловые реле в норме")
            dict["KK_counter_check"] = 0


def btn_delete_messages_fun():
    global messages
    messages.delete(0, 1000)

# Виджеты
var_message_list = Variable(value=dict["messages_list"]) # Сообщения
messages = Listbox(listvariable=var_message_list)
btn_QF = ttk.Button(text="QF", command=btn_QF_fun)
btn_SB1 = ttk.Button(text="SB1", command=btn_SB1_fun)
btn_SB2 = ttk.Button(text="SB2", command=btn_SB2_fun)
btn_SB3 = ttk.Button(text="SB3", command=btn_SB3_fun)
btn_DM = ttk.Button(text="Удалить сообщения", command=btn_delete_messages_fun)
var_ES = IntVar(value=0) # Переменная скорости двигателя
label_ES = ttk.Label(textvariable=var_ES, background="white", font=(50)) # Значение скорости
Label_ES_text = ttk.Label(text="Обороты двигателя", background="white", font=20) # Текст
var_KK = IntVar(value=0) # Переменная для бегунка
VScale = ttk.Scale(orient=VERTICAL, length=200, from_=0, to=100, variable=var_KK) # Бегунок значения перегрузки
Label_KK = ttk.Label(textvariable=var_KK, background="white", font=(20)) # Значение бегунка
Label_KK_text = ttk.Label(text="Превышение тока от номинала", background="white", font=(20)) # Текст

canvas_messages.create_window(3, 3, anchor=NW, window=messages, width=1794, height=197)
canvas.create_window(10, 10, anchor=NW, window=btn_QF, width=100, height=50)
canvas.create_window(130, 10, anchor=NW, window=btn_SB1, width=100, height=50)
canvas.create_window(250, 10, anchor=NW, window=btn_SB2, width=100, height=50)
canvas.create_window(370, 10, anchor=NW, window=btn_SB3, width=100, height=50)
canvas.create_window(10, 550, anchor=NW, window=btn_DM, width=150, height=50)
canvas.create_window(150+rpx, 430+rpy, anchor=NW, window=label_ES, width=50, height=50)
canvas.create_window(150+rpx, 470+rpy, anchor=NW, window=Label_ES_text, width=150, height=30)
canvas.create_window(10+20, 80+180, anchor=NW, window=VScale, width=50, height=200)
canvas.create_window(70+20, 80+180, anchor=NW, window=Label_KK, width=44, height=20)
canvas.create_window(70+20, 110+180, anchor=NW, window=Label_KK_text, width=250, height=20)

root.after(1000, period)
root.mainloop()