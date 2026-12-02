import json
import os

DB_PATH = os.path.join(os.path.expanduser("~/Documents"), "claim_history.json")

class ClaimStatusService:
    def __init__(self):
        # Create the database file if it doesn't exist
        if not os.path.exists(DB_PATH):
            with open(DB_PATH, "w") as f:
                json.dump({}, f)

    def load_db(self):
        with open(DB_PATH, "r") as f:
            return json.load(f)

    def save_db(self, data):
        with open(DB_PATH, "w") as f:
            json.dump(data, f, indent=4)

    def update_status(self, claim_id, status):
        db = self.load_db()

        # Append new status to claim history
        history = db.get(claim_id, [])
        history.append({"status": status})

        db[claim_id] = history
        self.save_db(db)

        return {"claim_id": claim_id, "history": history}

    def get_history(self, claim_id):
        db = self.load_db()
        return db.get(claim_id, [])
