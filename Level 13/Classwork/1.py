num1 = int(input("შეიყვანეთ რიცხვი: "))

if num1 > 0:
    print("დადებითია")
else:
    print("უარყოფითია")

age = int(input("შეიყვანეთ ასაკი: "))

if age > 18:
    print("სრულწლოვანია")
else:
    print("არასრულწლოვანია")

coin = int(input("შეიყვანეთ ქულა: "))

if coin > 50:
     print("ჩააბარა")
else:
     print("ვერ ჩააბარა")

password32 = str(input("შეიყვანეთ პაროლი: "))

if password32 == "python123":
     print("წვდომა ნებადართულია")
else:
     print("არასწორი პაროლი")