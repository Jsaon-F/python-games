# class ball:
#     def __init__(self,size,direction):
#         self.size = size
#         self.direction = direction
#     def __str__(self):
#         msg = "hi,i am a "+myball.size+" ball and i am "+myball.direction
#         return msg
#     def bounce(self):
#         if self.direction == "up":
#             self.direction = "down"
#         elif self.direction =="down":
#             self.direction = "up"
#     def pip(self):
#         if self.size == "small":
#             self.size = "big"
#         elif self.size == "big":
#             self.size ="huge"
#         elif self.size == "huge":
#             print("BOOM!")

# myball = ball("small","up")
# print("i have a ball")
# print(myball.direction)
# print(myball.size)
# print("now i am bouncing the ball")
# myball.bounce()
# print(myball.direction)
# print(myball)
# myball.pip()
# print(myball.size)
# myball.pip()
# print(myball.size)


#hotdog
state_list = ["raw","midium","nice","well_done","shit"]
class hotdog():
    def __init__(self):
        self.state = state_list[0]
        self.add = []
        print(self.state)
        print(self.add)
       
    def cook(self,time):
        val = state_list.index(self.state)
        #state_list.index(self.state) < 5 and len(state_list)-1>=val:
        try:
            val = val + time            #val到最后会消失的！
            if val > 4:
                val = 4
                print("Do not waste food any more!")
            self.state = state_list[val]#趁val还在，全局化修改变量
                # print(time)
                # print(val)
            print("Now we have a",self.state,"hotdog")
        except:
            print("REQUEST ERROR")
       
            
    
           
    def add_ingredients(self,ingredient):
        self.add.append(ingredient)
        print("Now we have",self.add)
dog = hotdog()
dog.cook(1)
dog.add_ingredients("onion")
dog.cook(1)
dog.cook(1)
dog.cook(1)
dog.cook(1)






