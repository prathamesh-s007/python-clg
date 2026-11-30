# create class course info 
class course_info:
    clg_name = "saraswati"
    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration = duration
    def showInfo(self):
        print(f"my course is {self.course_name} of duration{self.duration} at {self.clg_name}")

course_name = input("enter course name:")
duration = int(input("enter duration:"))
info = course_info(course_name,duration)
info.showInfo()