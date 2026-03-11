from typing import List, Dict

class Recommender:
    """Stub recommender to be replaced with real ML model.

    Methods:
    - update_user_event(user_id, event): process events to update user profile/embeddings
    - recommend(user_id, k=10): return list of recommended product ids
    """
    def __init__(self):
        # in-memory store for demo; production will use Redis/embedding DB
        self.user_profiles = {}

    def update_user_event(self, user_id: str, event: Dict):
        # event: {type: 'view'|'purchase', product_id: int, timestamp: str}
        self.user_profiles.setdefault(user_id, []).append(event)

    def recommend(self, user_id: str, k: int = 10) -> List[int]:
        # simple heuristic: return most-recently seen product_ids excluding duplicates
        events = self.user_profiles.get(user_id, [])
        seen = []
        for e in reversed(events):
            pid = e.get('product_id')
            if pid and pid not in seen:
                seen.append(pid)
            if len(seen) >= k:
                break
        return seen[:k]
