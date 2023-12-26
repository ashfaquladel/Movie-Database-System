from data.user_data import USER_DATA

class UserRepository():
    def get_users(self):
        return USER_DATA
    
    def add_user(self, user):
        USER_DATA.append({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

    def valid_user(self, user_id):
        for user in USER_DATA:
            if user['id'] == user_id:
                return True
        return False

    def add_favourite(self, movie_id, user_id):
        for user in USER_DATA:
            if user["id"] == user_id:
                if movie_id in user["favourites"]:
                    return False
                user["favourites"].append(movie_id)
                return True

    def remove_favourite(self, movie_id, user_id):
        for user in USER_DATA:
            if user["id"] == user_id:
                if movie_id not in user["favourites"]:
                    return False
                user["favourites"].remove(movie_id)
                return True

    def get_details(self, user_id):
        for user in USER_DATA:
            if user['id'] == user_id:
                return user