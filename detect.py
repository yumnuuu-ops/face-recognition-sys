import cv2

def detect_and_crop(image_path):
    alg = "haarcascade_frontalface_default.xml"
    haar_cascade = cv2.CascadeClassifier(alg)

    img = cv2.imread(image_path)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = haar_cascade.detectMultiScale(gray_img,
                                          scaleFactor=1.05,
                                          minNeighbors=2,
                                          minSize=(100,100)
                                          )
    i = 0
    for x, y, w, h in faces:
        cropped_image = img [y: y + h, x: x + w]
        target_file_name = 'stored-faces/' + str(i) + '.jpg'
        cv2.imwrite(target_file_name, cropped_image)
        i += 1

    print(f"{i} face(s) detected and saved to stored-faces/")

