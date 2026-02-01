import random
from tkinter import *
import time
root = Tk()
root.title("Psych Rythym!")
root.iconbitmap("PICsss.ico")
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))


def game():
    RGB_labelmod = Label(root,text = "                    ",padx=50, pady=30).grid(row= 2,column=4)
    Restartmod=Button(root, text="           ", borderwidth=0, padx=30, pady=30).grid(row=4 ,column=1)
    Endmod=Button(root, text="            ", borderwidth=0,padx=30, pady=30).grid(row=4 ,column=2)
    Conmod=Button(root, text="            ", borderwidth=0,padx=30, pady=30).grid(row= 4,column=3)
    comment=Label(root, text="              ",padx=30, pady=30).grid(row=1 ,column=3)
    colors = ["red","green","blue","yellow"]
    guess_colors = []
    random_colors = []

    contgame(colors,guess_colors,random_colors,5)


def contgame(colors,guess_colors,random_colors,n):
    RGB_labelmod = Label(root,text = "                    ",padx=50, pady=30).grid(row= 2,column=4)
    Restartmod=Button(root, text="           ", borderwidth=0, padx=30, pady=30).grid(row=4 ,column=1)
    Endmod=Button(root, text="            ", borderwidth=0,padx=30, pady=30).grid(row=4 ,column=2)
    Conmod=Button(root, text="            ", borderwidth=0,padx=30, pady=30).grid(row= 4,column=3)
    comment=Label(root, text="            ").grid(row=1 ,column=3)
    for _ in range(n):
        color = random.choice(colors)
        random_colors.append(color)
            
    v = random_colors

    def red_color():
        guess_colors.append("red")
        checker()

    def green_color():
        guess_colors.append("green")
        checker()
        
    def blue_color():
        guess_colors.append("blue")
        checker()
        
    def yellow_color():
        guess_colors.append("yellow")
        checker()



    def checker():
        print(guess_colors)
        if guess_colors[-1] == random_colors[0]:
            comment=Label(root, text="Correct").grid(row=1 ,column=3)
            score()
            del random_colors[0]
            if len(random_colors ) == 0:
                RGB_label = Label(root,text = "YOU WON :)", font=('Arial Rounded MT Bold',20)).grid(row= 2,column=4)
                Restart=Button(root, text="Restart",bg="#ddee00",padx=15, pady=15 ,borderwidth=3, command= lambda:restart()).grid(row=4 ,column=1)
                End=Button(root, text="End", bg="#ddaadd" ,padx=15, pady=15,borderwidth=3,command= lambda:end()).grid(row=4 ,column=2)
                red_button.config(bg="grey",state=DISABLED)
                green_button.config(bg="grey",state=DISABLED)
                blue_button.config(bg="grey",state=DISABLED)
                yellow_button.config(bg="grey",state=DISABLED)
                contnue=Button(root, text="Continue",padx=15, pady=15,bg="#ffaabb", command= lambda:contgame(colors,guess_colors,random_colors,n+1)).grid(row=4 ,column=3)              
        else:
            comment=Label(root, text="Wrong").grid(row=1 ,column=3)
            RGB_label = Label(root,text = "YOU LOSE :(", font=('Arial Rounded MT Bold',20) ).grid(row= 2,column=4)
            Restart=Button(root, text="Restart",bg="#ddee00",padx=15, pady=15, borderwidth=3, command= lambda:restart()).grid(row=4 ,column=1)
            End=Button(root, text="End",bg="#ddaadd" ,padx=15, pady=15, borderwidth=3,command= lambda:end()).grid(row=4 ,column=2)
            nocontnue=Button(root, text="", pady=30, padx=30, state=DISABLED, borderwidth=0) .grid(row=4 ,column=3)
            red_button.config(bg="grey",state=DISABLED)
            green_button.config(bg="grey",state=DISABLED)
            blue_button.config(bg="grey",state=DISABLED)
            yellow_button.config(bg="grey",state=DISABLED)
            my_label.config(text="        You can Do it :))         ",padx=15, pady=15)        
            

    def restart():
        game()

    def end():
        root.destroy()
        
    def score():
        score_1= len(guess_colors)
        Highest_score = Label(root,text="Your score:", bg="#bbeedd", font=('Helvatical bold',20)).grid(row=1,column=4)
        score_label = Label(root,text = score_1, bg="Orange", font=('Arial Hebrew',20) ).grid(row=1,column=5)
        
    score()

    def update():
        my_label.config(text = "You may now play the game !")

    my_label = Label(root,text = "       "+str(v)+"      ",font=('Arial Hebrew',20))
    my_label.grid(row= 0,column=4)
    my_label.after(3000,update)

    global red_button
    global green_button
    global blue_button
    global yellow_button 
    red_button = Button(root,command = lambda : red_color(),padx=100, pady=100,bg="red")
    red_button.grid(row=0,column=1)
    green_button = Button(root,command=  lambda : green_color(),padx=100,pady=100,bg="green")
    green_button.grid(row=0,column=2)
    blue_button = Button(root,command=  lambda :blue_color(),padx=100,pady=100,bg="blue")
    blue_button.grid(row=1,column=1)
    yellow_button = Button(root,command=  lambda : yellow_color(),padx=100,pady=100,bg="yellow")
    yellow_button.grid(row=1,column=2)

    root.mainloop()

game()
