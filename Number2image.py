from PIL import Image
import time

img=Image.new("RGB",(256,256))
def    upline():
    for i in range(0,256):
        for j in range(0,55):
            img.putpixel((i,j),(250,150,0))

def    midline():
    for i in range(256):
        for j in range(100,155):
            img.putpixel((i,j),(255,255,255))

def    downline():
    for i in range(256):
        for j in range(200,255):
            img.putpixel((i,j),(0,255,0))

def    right1():
    for i in range(200,256):
        for j in range(155):
            img.putpixel((i,j),(255,0,0))

def    right2():
    for i in range(200,256):
        for j in range(100,255):
            img.putpixel((i,j),(255,0,0))

def    left1():
    for i in range(56):
        for j in range(155):
            img.putpixel((i,j),(255,0,0))

def    left2():
    for i in range(56):
        for j in range(100,256):
            img.putpixel((i,j),(255,0,0))

# makeline()

def draw(Number):
    if Number==0:
        upline()
        downline()
        left1()
        left2()
        right1()
        right2()

    elif Number==1:
       right1()
       right2()
    elif Number==2:
       upline()
       midline()
       downline()
       right1()
       left2()

    elif Number==3:
       upline()
       midline()
       downline()
       right1()
       right2()

    elif Number==4:
       midline()
       left1()
       right1()
       right2()

    elif Number==5:
       upline()
       midline()
       downline()
       right2()
       left1()

    elif Number==6:
       upline()
       midline()
       downline()
       right2()
       left1()
       left2()

    elif Number==7:
       upline()
       right1()
       right2()


    elif Number==8:
       upline()
       midline()
       downline()
       right1()
       right2()
       left1()
       left2()

    elif Number==9:
       upline()
       midline()
       downline()
       right1()
       right2()
       left1()

Number=0
while Number!=-1:
    Number=eval(input("Enter a simple expression to get an amazing picture of its written solution: "))
    img=Image.new("RGB",(256,256))
    img.save("img.png")
    draw(Number)
    img.save("img.png")

