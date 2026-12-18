# === Stage 67: Профили пользователей ===
# Project: BookSwap
class UserProfile:
    def __init__(self, user_id, name, email):
        self.id = user_id
        self.name = name
        self.email = email
        self.is_active = False

    def activate(self):
        self.is_active = True

    def __repr__(self):
        return f"UserProfile(id={self.id}, name={self.name}, active={self.is_active})"


class ProfileManager:
    def __init__(self):
        self._profiles = {}
        self._active_id = None

    def register(self, user_id, name, email):
        profile = UserProfile(user_id, name, email)
        self._profiles[user_id] = profile
        self.set_active(user_id)
        return profile

    def set_active(self, user_id):
        if user_id in self._profiles:
            self._profiles[user_id].activate()
            self._active_id = user_id

    def current_profile(self):
        if self._active_id is not None:
            return self._profiles[self._active_id]
        return None

    def list_profiles(self):
        return list(self._profiles.values())

    def user_count(self):
        return len(self._profiles)
