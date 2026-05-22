qtlaptop = 0
qtphone = 0
qttablet = 0

while True:
    print("\n--- QUAN LY KHO ---")
    print("1. Xem bao cao")
    print("2. Nhap kho")
    print("3. Xuat kho")
    print("4. Canh bao hang ton")
    print("5. Thoat")
    
    chon = input("Chon chuc nang: ")
    
    if chon == "1":
        print("Laptop: ", end="")
        for i in range(qtlaptop):
            print("*", end="")
        print(" (", qtlaptop, ")")
        
        print("Phone: ", end="")
        for i in range(qtphone):
            print("*", end="")
        print(" (", qtphone, ")")
        
        print("Tablet: ", end="")
        for i in range(qttablet):
            print("*", end="")
        print(" (", qttablet, ")")
        
    elif chon == "2":
        print("1. Laptop, 2. Phone, 3. Tablet")
        loai = input("Chon loai hang: ")
        
        sl = -1
        while sl < 0:
            sl = int(input("Nhap so luong: "))
            
        if loai == "1":
            qtlaptop = qtlaptop + sl
        elif loai == "2":
            qtphone = qtphone + sl
        elif loai == "3":
            qttablet = qttablet + sl
        else:
            print("Khong co loai nay!")
            
    elif chon == "3":
        print("1. Laptop, 2. Phone, 3. Tablet")
        loai = input("Chon loai hang: ")
        
        sl = -1
        while sl < 0:
            sl = int(input("Nhap so luong xuat: "))
            
        if loai == "1":
            if sl <= qtlaptop:
                qtlaptop = qtlaptop - sl
            else:
                print("Khong du hang!")
        elif loai == "2":
            if sl <= qtphone:
                qtphone = qtphone - sl
            else:
                print("Khong du hang!")
        elif loai == "3":
            if sl <= qttablet:
                qttablet = qttablet - sl
            else:
                print("Khong du hang!")
        else:
            print("Khong co loai nay!")
            
    elif chon == "4":
        if qtlaptop < 5:
            print("Canh bao: Laptop con it!")
        if qtphone < 5:
            print("Canh bao: Phone con it!")
        if qttablet < 5:
            print("Canh bao: Tablet con it!")
            
    elif chon == "5":
        break
    else:
        print("Nhap sai, chon lai!")