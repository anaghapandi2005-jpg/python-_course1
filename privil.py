class Privileges():
    def __init__(self):
        privileges=[]
    def show_privileges(self):
        self.privileges=["can add post","can delete post","can ban user"]
        print(f"privileges:\n{self.privileges[0]}")
        print(f"{self.privileges[1]}")
        print(f"{self.privileges[2]}")