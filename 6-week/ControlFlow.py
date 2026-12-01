


print("_" * 40);
print("_" * 40);
print("_" * 20 + "Calu" +  "-" * 16);
counter = num1=  num2 = 0



rst = 0
print("_" * 40);
print("_" * 40);



while True :
        
    while counter < 3:
        num1= input("give me the  first number a =: ").strip();
        if num1.isdigit() :
            num1 = float(num1)
            break
        counter += 1
    if counter != 3 :
        counter = 0 
        while counter < 3:
            num2= input("give me the  second number b =: ").strip();
            if num2.isdigit() :
                num2 = float(num2)
                break
        counter += 1
    if counter != 3  :
        op = input("choose your operation = + Or - Or * Or / Or % \n :").strip()
        top = op in ["+","-","*","%","/"]
        if  top  and  num2 and num2 :
            if op == "+" :
                rst = num1 + num2;
            elif op == "-" :
                rst = num1 - num2;
            elif op == "*" :
                rst = num1 * num2;
            elif op == "/" :
                if num2 != 0 :
                    rst = num1 / num2; 
                else :
                    print ("operation impossible -_-!")
            elif op == "%":
                if num2 != 0 :
                    rst = num1 % num2; 
                else :
                    print ("operation impossible -_-!")
            print(f"{num1} {op} {num2} = {rst}")
            desion = input("do yo want to continue yes or non = ")
            if desion == "non" :
                break ;
        else :
            print("error -_-!!")
    else :
        print("error -_-!!")
        break


    

# [num1 20] [operation +] [num2]
# Example One 20 + 40 = 60
# Example Two 20 * 40 = 800