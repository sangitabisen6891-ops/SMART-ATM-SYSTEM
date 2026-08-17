class Smartatm:
    balance=5000
    ownername='Piyush Bisen'
    t=0 
    wi=0
    d=0
    def bal(self):
        print(f'OWNER={self.ownername}\nBALANCE={self.balance}')
    def with_(self):
        if self.wi > self.balance:
            print('insufficient funds')
        elif self.wi <= 0:
            print('invalid amount')
        elif self.wi < self.balance:
            self.t=self.balance-self.wi
            return f'Withdrawal of ruppes {self.wi} is successfull \nYour current balance is {self.t} '
    def dipo(self):
        if self.d <= 0:
            print('Please enter a valid amount')
        else:
            self.t=self.balance + self.d
            return f' Deposit of ruppes {self.d} in your account is done successfully !!\n Your current balance is {self.t}'        
    print('------------------------')
    print('CONSOLE BANKING SYSTEM')
    print('------------------------')
attempts=0
while attempts < 3:
    pi=float(input('enter the six digit pin='))
    if pi==123456:
        print('access granted')
        b1=Smartatm()
        print(b1.bal())
        print('------------------------')
        print('CONSOLE BANKING SYSTEM')
        print('------------------------')
        print('1.Withidraw \n2.deposit \n3.Check Balance')
        print('------------------------')
        ch=int(input('enter the choice of operation you want to perform='))   
        if ch==1:
            print('--WItHDRAW--')
            b1.wi=float(input('how much money you want to withdraw='))
            print(b1.with_())
            break
        if ch==2:
            print('--DEPOSIT--')
            b1.d=float(input('Enter the amount of money you want to deposit='))
            print(b1.dipo())
            break
        if ch==3:
            print(f'Your account current balance is {b1.balance}')
            break
    else:
        print('access denied!!')
        attempts+=1
else:
    print('card blocked!!')
    

    


   
    