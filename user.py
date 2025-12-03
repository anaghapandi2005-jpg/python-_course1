class User:
    def __init__(self, first_name, last_name, username, email, location):
        self.first_name=first_name
        self.last_name=last_name
        self.username=username
        self.email=email
        self.location=location
    def describe_user(self):
        print(f"name={self.first_name} {self.last_name} \nusername={self.username} \nemail={self.email}\nlocation={self.location}")
    def greet(self):
        print(f"good morning {self.first_name}")

    
