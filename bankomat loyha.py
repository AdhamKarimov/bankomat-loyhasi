import json
def r_karta():
    try:
        with open("karta malumot.json","r") as f:
            data=json.load(f)
            return dict(data)
    except:
        return False

def w_kartalar(data):
    with open("karta malumot.json","w") as f:
        return json.dump(data,f,indent=4)

def karta_raqam_tek(s:str):
    s2=s.replace(" ","")
    return len(s2)==16 and s2.isdigit()

def kirish():
    kartalar=r_karta()
    if not kartalar:
        return None

    while True:
        karta_raqam= input("karta raqamni kiriting💳:").strip()
        if not karta_raqam_tek(karta_raqam):
            print("⚠️karta raqam 16ta raqamdan ibirat bo'lishi kerak")
            continue
        id=karta_raqam.replace(" ","")
        if id not in kartalar:
            print("karta malumotlari topilmadi💳❌")
        if id in kartalar:
            for urinish in range(3):
                pin=input("PIN🙈: ").strip()
                if kartalar[id]["PIN"]==pin:
                    print("Pin to'g'ri xush kelibsiz🎉")
                    return id
                else:
                    qolgan=2-urinish
                    if qolgan>=0:
                        print(f"Pin xato ❌ qolgan urinishlar soni:{qolgan}")
            return None

def foydalanuvchi_menyu(id):
    if id is None:
        return
    while True:
        kartalar = r_karta()
        print("==============\n"
            "🄱🄰🄽🄺🄾🄼🄰🅃 🄼🄴🄽🅈🅄🏧\n"
              "==============\n"
              "1️⃣.Balansni ko'rish💵\n"
              "2️⃣.pul yechish📤\n"
              "3️⃣.pul qo'shish📥\n"
              "4️⃣.SMS xizmatini o'chirish yoqish📬\n"
              "5️⃣.pin o'zgartirish🔓\n"
              "6️⃣.barcha malumotlarni ko'rishℹ️\n"
              "7️⃣.chiqish❌\n")
        tanlov=input("tanlovingizni kiriting>>")


        if tanlov=="1":
            print(f"sizning balansingiz💵:{kartalar[id]['balansi']} so'm")
        elif tanlov=="2":
            try:
                miqdor=int(input("yechmoqchi bo'lgan summangizni kiriting💵:").strip())

            except:
                print("iltimos butun son kiriting")
                continue
            kamissiya=int(miqdor*0.01)
            jami=miqdor+kamissiya
            if kartalar[id]["balansi"]>=jami:
                kartalar[id]["balansi"]-=jami
                w_kartalar(kartalar)
                print(f"{miqdor} 💵so'm yechildi\nkamissiya:💵{kamissiya}so'm\nbalans💵:{kartalar[id]["balansi"]}so'm")
            else:
                print("balansda mablag' yetarli emas")

        elif tanlov =="3":
            try:
                miqdor=int(input("qo'shmoqchi bo'lgan summangizni kiriting:").strip())
            except:
                print("butun son kiriting")
                continue
            kamissiya=int(miqdor*0.01)
            tushadigan=miqdor-kamissiya
            kartalar[id]["balansi"]+=tushadigan
            w_kartalar(kartalar)
            print(f"{miqdor}💵so'm qoshildi\nkamissiya:💵{kamissiya}so'm\nbalansin💵:{kartalar[id]["balansi"]}so'm")

        elif tanlov=="4":
            try:
                sms=kartalar[id]["sms xabarnoma"]
            except:
                sms="-"
            print(f"saqlangan sms raqam:{sms}")
            yangi_sms=input("✅️Yangi sms yuborilishi kerak bo'lgan raqamni kiriting,❌bekor qilish uchun enter bosing")
            if yangi_sms:
                kartalar[id]["sms xabarnoma"]=yangi_sms
                w_kartalar(kartalar)
                print("✅️sms xabarnoma yabngilandi")
            else:
                print("❌bekor qilindi")
        elif tanlov=="5":
            try:
                PIN=kartalar[id]["PIN"]
            except:
                PIN="-"
            print(f"Joriy pin{PIN}")
            yangi_PIN=input("✅️yangi pin kiriting ,❌bekor qilish uchun enter bosing")
            if yangi_PIN:
                kartalar[id]["PIN"]=yangi_PIN
                w_kartalar(kartalar)
                print("PIN yabngilandi✅️")
            else:
                print("bekor qilindi❌")


        elif tanlov=="6":
            print("sizning karta malumotlaringiz✅️")
            for k,v in kartalar[id].items():
                print(f"{k}:{v}")
        elif tanlov=="7":
            break
        else:
            print("noto'g'ri tanlov❌")
id=kirish()
foydalanuvchi_menyu(id)