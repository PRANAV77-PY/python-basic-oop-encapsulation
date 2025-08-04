class Student:
    def __init__(self,name,mark):
        self.__name = name
        self.__mark = mark

    def new_mark(self,new_mark):
        if new_mark > 0:
            self.__mark = new_mark
        else:
            print('Student Fail')

    def get_mark(self):
        return self.__mark
    
#object create
s = Student('Pranav',75)
s.new_mark(90)
print('Updated NEW MARK',s.get_mark())


        