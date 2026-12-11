from pathlib import Path

#current working directry
root = Path(".")

#Folders to create

folders=[
    "data/raw",
    "data/processed",
    "src/ingestion",
    "src/retrieval",
    "src/rag",
    "src/agents",
    "src/tools",
    "src/database",
    "vector_db",
    "data/raw/central",
]

#Files to create

# files=[
#     "app/main.py",
#     "requirements.txt",
#     "ingest_sample_kb.py",
#     "run.py",
#     ".env",
# ]


#create folders
for folder in folders:
    (root/folder).mkdir(parents=True, exist_ok=True)

# #create files
# for file in files:
#     (root/file).touch(exist_ok=True)


print("Project Folders created successfully!!")