# convert degree to farenheit and vice versa

def d2f(deg)->int:
    fah = 1.8*deg+32
    return fah

def f2d(fah)->int:
    deg = (fah-32)*(5/9)
    return deg


def main():
    while(True):
        print("enter one of the following choice:")
        print("1. To convert degree into fahrenheit")
        print("2. To convert fahrenheit to degree")
        print("3. To exit\n")
        
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print(ValueError)
            continue
        
        if choice==1:
            try:
                deg = float(input("Enter temp in degree: "))
            except ValueError:
                print("enter valid temperature")
                continue
            print(f"{deg} Degree celcius = {d2f(deg)}F")
        elif choice == 2:
            try:
                f = float(input("Enter temp in fahrenheit: "))
            except ValueError:
                print("enter valid temperature")
                continue
            print(f"{f} F = {f2d(f)} Deg Celcius")
        elif choice ==3:
            print("Bye!")
            break
        else:
            print("Enter a valid choice")
    
if __name__=="__main__":
    main()
            
    