#Импорт библиотек: Импортируем библиотеку OpenCV.
import cv2, imutils, easyocr

reader = easyocr.Reader(['en']) # Set the language of the OCR engine

faces = cv2.CascadeClassifier('model/haarcascade_russian_plate_number.xml')

title = 'Camera RTSP'
width = 720

#URL RTSP-потока: Задаем URL RTSP-потока. Обычно он имеет формат rtsp://username:password@ip_address:port/path.
camera = 'rtsp://user_remote_1:JU9eB81P@85.141.100.204:5541/ISAPI/Streaming/Channels/101' # 0 or 'rtsp://104.194.11.25:555/livedemocam'
#rtsp://user_remote_1:JU9eB81P@85.141.100.204:5541/ISAPI/Streaming/Channels/101
#rtsp://user_remote_1:2ujfNX8S@85.141.100.204:5542/ISAPI/Streaming/Channels/101
#rtsp://user_remote_1:KxGaITu7@85.141.100.204:5543/ISAPI/Streaming/Channels/101

#Создание объекта VideoCapture: Создаем объект cv2.VideoCapture с указанным URL.
cap = cv2.VideoCapture(camera)

width_org = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height_org = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))
#print(f'Width: {width_org} | Height: {height_org} | FPS: {fps}')

while True:
    #Проверка открытия потока: Проверяем, удалось ли открыть поток.
    ret, img = cap.read()
    #img = imutils.resize(img, width=width)
    img = imutils.resize(img)
    #img = cv2.imread('images/car.jpg')
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    results = faces.detectMultiScale(img, scaleFactor=3.5)

    #Чтение кадров: В цикле читаем кадры из потока и отображаем их с помощью cv2.imshow.
    for (x, y, w, h) in results:
       cv2.rectangle(img, (x, y) , (x + w, y + h), (0, 0, 255), thickness=3)
       cropped = gray[y:y + h , x:x + w]
       result = reader.readtext(cropped, detail=0)
       print(result)
    cv2.imshow(title, img)
    #Выход из цикла: Выход из цикла осуществляется по нажатию клавиши 'q'.
    if cv2.waitKey(10) == 27 or cv2.getWindowProperty(title, cv2.WND_PROP_VISIBLE) < 1: # Если нажал на Esc или на кнопку X
        break

#Освобождение ресурсов: Освобождаем ресурсы и закрываем все окна.
cap.release()
cv2.destroyAllWindows()




