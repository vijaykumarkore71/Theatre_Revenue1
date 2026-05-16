import tkinter as tk
class MovieRevenue:

    def revenue(self):
        tickets = int(e1.get())

#Calculation
        if tickets <= 10:
            amount = tickets * 150
        else:
            amount = (10 * 150) + (tickets - 10) * 125

        result.config(text="Revenue = " + str(amount))

        with open("revenue.txt", "a") as file:
            file.write(
                "Tickets = " + str(tickets) +
                "  Revenue = " + str(amount) + "\n" )

obj = MovieRevenue()

mainwindow = tk.Tk()
mainwindow.title("Theatre Revenue")
mainwindow.geometry("300x200")

tk.Label(mainwindow,text="Theatre Revenue Generator").pack()

tk.Label(mainwindow,text="Enter Tickets Sold").pack()


e1 = tk.Entry(mainwindow)
e1.pack()


tk.Button( mainwindow,text="Generate Revenue",command=obj.revenue,
    bg="blue",
    fg="white").pack(pady=10)


result = tk.Label(mainwindow, text="")
result.pack()

mainwindow.mainloop()