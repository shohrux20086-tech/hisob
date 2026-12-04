class Bank:
   
    def __init__(self,foydalanuvchi=None,foydalanuvchi1=None):
        self.__balans = 0           
        self.foydalanuvchi1 = foydalanuvchi1  
        self.foydalanuvchi = foydalanuvchi          
        
    @property     
    def ozodqilish(self):
       return self.__balans 
    
    def baza(self):
        print(f"Sizning balansingiz {self.__balans}\n")         
        self.foydalanuvchi = input("ismiyiz :")  
        if self.foydalanuvchi != ' ':   
            if self.foydalanuvchi.isalpha():
              print(f"Salom {self.foydalanuvchi}\n") 
              while True:
                  try:
                    self.foydalanuvchi1 = int(input("Salom qancha narx kiritmoqchisiz :")) 
                    if self.foydalanuvchi1 == 'chiqish' or self.foydalanuvchi1 ==' ':
                        break
                  except ValueError:
                       print("Bu xato Faqat raqam yozing :")
                  break  
   
    def pul_qosh(self):
        if self.foydalanuvchi1 > 3000:
            print(f"hisob amalga oshirilmoqda ?")  
            self.__balans += self.foydalanuvchi1
            return f"Hisob yangilandi {self.__balans}"
        else:
            return f"foydalanuvchi iltimos normal summa kiriting!"
         
g = Bank()
print(g.ozodqilish)
g.baza()
print(g.pul_qosh())    
