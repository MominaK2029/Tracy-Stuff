from turtle import*
# sets Background
bgcolor()

# Creates background rectangle
shape("turtle")
pensize(5)
speed("fastest")
penup()
goto(-240, -270)
pendown()
color("#c7e4ff")
begin_fill()
#square
for i in range (2):
    forward(500)
    left(90)
    forward(550)
    left(90)
end_fill()
penup()
#Messages Writing
color("Black")
goto(-210, 220)
write("Lillian's Book Shelf", font = ("Courier", 28, "bold"))

# Rounded Bottom
goto(-240, -270)
pendown()
color("#42679E")
begin_fill()
circle(10, -180)
left(180)
forward(500)
right(180)
circle(10, -180)
left(180)
forward(500)
end_fill()
penup()

# Rounded Top
goto(-240, 280)
pendown()
color("#42679E")
begin_fill()
left(180)
circle(10, -180)
right(180)
forward(500)
left(180)
circle(10, -180)
right(180)
forward(500)
end_fill()
penup()

# Shelves
color("#59B8DD")
goto(-240, 60)
pendown()
left(180)
pensize(8)
forward(500)
penup()
left(-180)

#Rectangle function
def rectangle(x, y):
    goto(x, y)
    pendown()
    begin_fill()
    left(90)
    forward(120)
    left(90)
    forward(100)
    left(90)
    forward(120)
    left(90)
    forward(100)
    penup()
    end_fill()
    
color("#42679E")
# dictionary
book_list = {
    "The Alchemyst" : "M. Scott",
    "Kane Chronicles" : "R. Riordan",
    "Librarian Spy" : "M. Martin",
    "The Selection" : "K. Cass",
    "The Book Theif" : "M. Zusak",
}



#makes rectangles
rectangle(-190, 190)
rectangle(-60, 190)
rectangle(65, 190)
rectangle(-190, 40)
rectangle(-60, 40)


color("#A6AAFF")
goto(-190, 160)

item = 0

x = -185
y = 110

# Puts books

for index, (name, author) in enumerate(book_list.items()):
    penup()
    goto(x, y)
    write(f"{name} \n by \n {author}", font = ("Courier", 8, "bold"))
    item += 1
    if item % 3 == 0:
        x = -185
        y -= 150
    else:
        x += 126
hideturtle()
done()