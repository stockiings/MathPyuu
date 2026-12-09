import cv2
import numpy as np
from PIL import Image
import requests
from io import BytesIO

"""
    my first _really_ technical project?

    hope it goes well.
    Inspired by a yt video I'll link here eventually

    possible function algorithm:

    to remove redundant lines:
    while true
        check next pair of points
        if the slope is the same, add their last x position to the x domain, and last y position to the y domain, then delete those pair of points.
        if the slope is different, break
        
"""

def generate_equations(contours):
    equations = []
    contours = [contour.reshape(-1, 2).tolist() for contour in contours]
    z=0
    # y=mx+b
    for i,  contour in enumerate(contours): # contour is the current contour. contours[i+1] is the next contour
        for j in range(len(contour)-1):
           z+=1            
           if contour[j+1][0] == contour[j][0]:
               if z %2==0:
                    pass
                    # equations.append("x = " + str(contour[j][0]))
               continue
           m=(contour[j+1][1] - contour[j][1])/ (contour[j+1][0]-contour[j][0]) # slope calculation
           
           b = contour[j][1]-(m*contour[j][0]) # finding the y-intercept
           
           # domain
           x_min = min(contour[j][0], contour[j+1][0])
           x_max = max(contour[j][0], contour[j+1][0])
           
           # y_range
           y_min = min(contour[j][1], contour[j+1][1])
           y_max = max(contour[j][1], contour[j+1][1])
           
           domain = (x_min, x_max)
           y_range = (y_min, y_max)
           equation="y=" +str(m)+ "x + " + str(b) + ' \left\{'+ str(domain[0]) +' <= x <='+ str(domain[1]) + r'\right\} \left\{'+ str(y_range[0]) +' <= y <='+ str(y_range[1]) + r'\right\}'
           if equation not in equations and z%2==0:
            equations.append(equation)
    return equations

option=None
while option != 1 and option !=2: 
    print("(1) import image from url")
    print("(2) import image for computer")
    try:
        option=int(input(">> "))
    except:
        pass

if option ==1:
    
    # fetches image from url
    url=input("enter the url to your image: ")
    image = cv2.imdecode(np.frombuffer(requests.get(url).content, np.uint8), cv2.IMREAD_COLOR
)
    
else:
    
    # reads the image from a path
    image_path=input("enter the path to your image: ")
    print("loading image from " + image_path)
    image = cv2.imread(image_path)
image=cv2.flip(image, 0)
    
print("successful.")

# converting the image to grayscale
print("converting to grayscale.")
grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
print("successfully converted to grayscale")

# edge detection using canny
print("detecting edges...")
edged = cv2.Canny(grayscale,30, 150) # makes it easier to get shapes & objects

# finding contours
print("Finding contours")
contours, heirarchy = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

print("contours found. Displaying image")
print("Number of Contours Found: " +str(len(contours)))

# display canny edges after contouring
cv2.drawContours(image,contours, -1, (255,255, 255), 3) # actually draws the contours

print("Would you like to convert to linear functions?")

answer=None
while answer != 1 and answer !=2:
    print("(1) yes")
    print("(2) no")
    try:
        answer=int(input(">> "))
    except:
        pass
if answer != 1:
    print("have a great day!")
else:
    print("Generating equations")
    equations = generate_equations(contours)
    print("equations generated")
    filename = input("enter the name of your image: ")
    file = open(str(filename), "w")
    for equation in equations:
        file.write(equation + "\n")
    file.close()
