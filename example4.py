class ATM:
    def __init__(self,pin):
        self.__pin = pin

    def change_pin(self,old_pin,new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print('PIN changed sucessfully')
        else:
            print('Incorrect old PIN')

    def get_pin(self):
        return self.__pin
    
#object create
atm = ATM('1223')
atm.change_pin('1223','4567')
print('Updated PIN',atm.get_pin())
