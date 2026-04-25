# Face Recogniser 2000

A face recognition and comparison system built with Python.

Detects faces from a group image, converts them to vector embeddings using CLIP, stores them in a PostgreSQL database, and finds the closest matching face when given a new image.

## Tech Stack
- **OpenCV** — face detection via Haar cascade
- **CLIP** (via imgbeddings) — image to vector embeddings
- **pgvector** — vector similarity search
- **Supabase** — cloud PostgreSQL database
- **Python** — core language

## How It Works
1. Detects and crops faces from a source image
2. Converts each face to a 768-dimension vector embedding using CLIP
3. Stores embeddings in Supabase with pgvector
4. Compares a new face against the database and returns the closest match

## Setup
1. Clone the repo
2. Create a virtual environment and install dependencies:
pip install opencv-python
pip install imgbeddings
pip install transformers
pip install tokenizers
pip install onnxruntime
pip install scikit-learn
pip install Pillow
pip install numpy
pip install psycopg2-binary
3. Create a `config.py` file with your Supabase connection string:
```python
DB_URI = "your_supabase_connection_string"
```
4. Run the program:

Yumnu — Computer Science (AI) Student at Asia Pacific University