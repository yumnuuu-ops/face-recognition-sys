import os
import psycopg2
from PIL import Image
from imgbeddings import imgbeddings
from config import DB_URI


def store_embeddings():
    conn = psycopg2.connect(DB_URI)
    ibed = imgbeddings()

    for filename in os.listdir("stored-faces"):
        img = Image.open("stored-faces/"+filename)
        embedding = ibed.to_embeddings(img)
        cur = conn.cursor()
        #cur.execute("INSERT INTO pictures values (%s, %s)", (filename, embedding[0].tolist()))
        cur.execute("INSERT INTO pictures values (%s, %s) ON CONFLICT (picture) DO NOTHING",
                    (filename, embedding[0].tolist()))
    conn.commit()
    conn.close()
    print("All embeddings stored successfully.")

