import warnings
warnings.filterwarnings("ignore")

from detect import detect_and_crop
from embed import store_embeddings
from compare import compare_face

print("___ Face Recogniser 2000 ___")


print("\n__ Phase 1: Detecting and cropping face")
image_path = input("Enter the path to your source image: ").strip()
detect_and_crop(image_path)

print("\n__ Phase 2: Storing embeddings in Supabase __")
store_embeddings()

while True:
    print("__ Phase 3: Comparing a new Face __")
    print("Options:")
    print(" [1] Compare another image")
    print(" [2] Change source image")
    print(" [3] Exit")

    choice = input("\nEnter choice(1/2/3): ").strip()

    if choice == "1":
        compare_face()
    elif choice == "2":
        print("\n__ Phase 1: Detecting and cropping new source image")
        image_path = input("Enter the path to your source image:").strip()
        detect_and_crop(image_path)
        print("\n")
compare_face()

#E:\APU YEAR 2 SEM 2\PROJECTS\PythonFaceRecognition\images\LianardoTobyJonahEdward.jpg