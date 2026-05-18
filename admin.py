class Admin:
    def __init__(self,username,password):
        self.username = username
        self.password = password 

    def login(self,username,password):
        return self.username == username and self.password == password 