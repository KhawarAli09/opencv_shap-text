import cv2

img = input("Enter image location: ")

img = cv2.imread(img)

def line(choice,img):
    x1 = int(input("values of x1: "))
    y1 = int(input("values of y1: "))
    x2 = int(input("values of x2: "))
    y2 = int(input('values of y2: ') )
    p1 = (x1,y1)
    p2 = (x2,y2)
    color = (255,0,0)
    pic = cv2.line(img,p1,p2,color,2)
    isshow = input("show image 1 or save image 0" )
    show_or_save(isshow,pic)

def rectangle(choice,img):
    x1 = int(input("values of x1: "))
    y1 = int(input("values of y1: "))
    x2 = int(input("values of x2: "))
    y2 = int(input('values of y2: ') )
    p1 = (x1,y1)#CORNER 1 LEFT TOP
    p2 = (x2,y2)# CORNER 2 RIGHT BOTTOM
    color = (255,0,0)
    pic = cv2.rectangle(img,p1,p2,color,2)
    isshow = input("show image 1 or save image 0" )
    show_or_save(isshow,pic)

def circle(choice,img):
    x1 = int(input("values of x: "))
    y1 = int(input("values of y: "))
    p1 = (x1,y1)#CORNER 1 LEFT TOP
    radius = 100
    color = (255,0,0)
    pic = cv2.circle(img,p1,radius,color,2)
    isshow = input("show image 1 or save image 0: " )
    show_or_save(isshow,pic)

def text(choice,img):
    value = input("enter text: " )
    color = (255,0,0)
    pic = cv2.putText(img,value,(100,250),cv2.FONT_HERSHEY_COMPLEX,2,color,3)
    isshow = input("show image 1 or save image 0" )
    show_or_save(isshow,pic)

def show_or_save (isshow,pic):
    if isshow == '1':
        cv2.imshow("Line",pic)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif isshow == '0':
        path = input("path:")
        cv2.imwrite(path,pic)
    else:
        print("invalid input")

if img is not None:
    choice = input("'Line','circle','rectangle','text',what you want!: ")
#line
    if choice == 'line':
        line(choice,img)
#rectangle
    elif choice == 'rectangle':
        rectangle(choice,img)    

#circle
    elif choice == 'circle':
        circle(choice,img)

# write
    elif choice == 'text':
        text(choice,img)
