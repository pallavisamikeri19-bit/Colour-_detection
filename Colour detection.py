import cv2
import pandas as pd
import numpy as np

r = g = b = xpos = ypos = 0

index = ["color", "color_name", "hex", "R", "G", "B"]

csv = pd.read_csv(
    r"C:\Users\win 11\Desktop\KUTTY!!\colors.csv",
    names=index,
    header=None
)

# -----------------------------
# Load dataset (colors.csv)
# -----------------------------

# -----------------------------
# Read Image
# -----------------------------
img = cv2.imread(r"C:\Users\win 11\Desktop\KUTTY!!\sample.jpg.jpg")
if img is None:
    print("Image not found!")
    exit()
clicked = False
r = g = b = xpos = ypos = 0

def getColorName(R, G, B):
    minimum = 10000
    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        if d < minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname
def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked

    if event == cv2.EVENT_LBUTTONDBLCLK:
        clicked = True
        xpos = x
        ypos = y
        b, g, r = img[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

cv2.namedWindow("Color Detection", cv2.WINDOW_NORMAL)
cv2.imshow("Color Detection", img)
cv2.waitKey(1)
cv2.setMouseCallback("Color Detection", draw_function)

while True:
    cv2.imshow("Color Detection", img)

    if clicked:
        cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)

        text = getColorName(r, g, b)
        hex_code = '#{:02x}{:02x}{:02x}'.format(r, g, b)

        cv2.putText(img, text, (50, 50),
                    2, 0.8, (255, 255, 255), 2)
        cv2.putText(img, f"RGB: {r}, {g}, {b}",
            (50, 100), 2, 0.7, (255, 255, 255), 2)

        cv2.putText(img, f"HEX: {hex_code}",
            (50, 140), 2, 0.7, (255, 255, 255), 2)

    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()
if img is None:
    print("Image not found!")
    exit()
img = cv2.resize(img, (800, 600))
print(img.shape)
cv2.imshow("Colour Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

clicked = False
r = g = b = xpos = ypos = 0

# -----------------------------
# Function to get color name
# -----------------------------
def getColorName(R, G, B):
    minimum = 10000
    cname = ""

    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + \
            abs(G - int(csv.loc[i, "G"])) + \
            abs(B - int(csv.loc[i, "B"]))

        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]

    return cname

# -----------------------------
# Mouse click event
# -----------------------------
def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked

    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
        xpos = x
        ypos = y

        b, g, r = img[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

# -----------------------------
# Main loop
# -----------------------------
cv2.namedWindow('Color Detection')
cv2.setMouseCallback('Color Detection', draw_function)

while True:
    cv2.imshow("Color Detection", img)

    if clicked:
        # Draw rectangle
        cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)

        text = getColorName(r, g, b) + f'  R={r} G={g} B={b}'

        # Text color (white/black depending on bg)
        if (r + g + b) >= 600:
            cv2.putText(img, text, (50, 50), 2, 0.8, (0, 0, 0), 2)
        else:
            cv2.putText(img, text, (50, 50), 2, 0.8, (255, 255, 255), 2)

        clicked = False

    # Press ESC to exit
    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()
