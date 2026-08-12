#features of class
#constructors
class Facebookpost:
    # member variable
    post_id=123456
    #member functions
    #self is facilatator where we can access outside the class also using self
    def __init__(self,a):
        self.var=25
        print(f"constructor:{a}")

    def like(self):
        self.x=15
        print("liked the pic")

    def comment(self):
        print(f"commented the pic:{self.x}")
obj=Facebookpost(50)
# print(obj.post_id)
# obj.like()
# obj.comment()
