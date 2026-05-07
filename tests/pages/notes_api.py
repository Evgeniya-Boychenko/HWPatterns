import requests

BASE_URL = "http://127.0.0.1:8000"


class NotesAPI:
    def create_note(self, payload):
        return requests.post(f"{BASE_URL}/notes", json=payload)

    def get_all_notes(self):
        return requests.get(f"{BASE_URL}/notes")

    def get_note_by_id(self, note_id):
        return requests.get(f"{BASE_URL}/notes/{note_id}")

    def update_note(self, note_id, payload):
        return requests.put(f"{BASE_URL}/notes/{note_id}", json=payload)

    def delete_note(self, note_id):
        return requests.delete(f"{BASE_URL}/notes/{note_id}")