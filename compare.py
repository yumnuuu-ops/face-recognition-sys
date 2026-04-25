import psycopg2
from PIL import Image
from imgbeddings import imgbeddings
from config import DB_URI

def compare_face():
    file_name = input("Enter the path to the image you want to compare: ").strip()

    img = Image.open(file_name)
    ibed = imgbeddings()
    embedding = ibed.to_embeddings(img)

    conn = psycopg2.connect(DB_URI)
    cur = conn.cursor()

    string_representation = "[" + ",".join(str(x) for x in embedding[0].tolist()) + "]"
    cur.execute("SELECT * FROM pictures ORDER BY embedding <-> %s LIMIT 1;", (string_representation,) )
    rows = cur.fetchall()

    if rows:
        print(f"Best match found: stored-faces/{rows[0][0]}")
    else:
        print("No match found..")

    cur.close()
    conn.close()
