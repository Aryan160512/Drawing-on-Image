import cv2

bridge = cv2.imread('Homework\Images\Bridge.jpg')
bridge = cv2.resize(bridge, (1000, 600))

cv2.line(bridge, (0, 300), (1000, 300), (255, 0, 0), 5, 1)
cv2.line(bridge, (500, 0), (500, 600), (0, 0, 255), 5, 1)

cv2.rectangle(bridge, (100, 200), (300, 275), (0, 255, 0), 5)
cv2.rectangle(bridge, (75, 100), (325, 175), (0, 255, 0), -1)
cv2.putText(bridge, 'Skyscrapers', (100, 150), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 0), 5)

cv2.imshow('Golden Gate Bridge', bridge)
cv2.waitKey(0)