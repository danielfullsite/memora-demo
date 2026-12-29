"""The shop's notes, kept in a LanceDB database on disk between runs."""
import lancedb


def notes(folder="data/notes"):
    db = lancedb.connect(folder)
    if "notes" in db.table_names():
        return db.open_table("notes")
    table = db.create_table("notes", [{"text": "The university shop opens at nine."}])
    table.create_fts_index("text")
    return table


def find_note(words):
    return notes().search(words, query_type="fts").limit(5).to_list()
