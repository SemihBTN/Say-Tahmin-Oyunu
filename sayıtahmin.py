import random
print("Sayı tahmin oyununa hoş geldiniz. \nWelcome to number guessing game")
sayi = random.randint(0,25)
max_deneme = 5
deneme = 0
   
while deneme < max_deneme:
    tahmin_input = input(f"Sayı giriniz : (Çıkış yapmak için q'ya basınız.Kalan deneme: {max_deneme - deneme})")

    if tahmin_input.lower() == "q":
        print("Çıkış yapılıyor...")
        break

    try:
        tahmin = int(tahmin_input)
        if tahmin < 0 or tahmin > 25:
            print("Belirtilen aralıkta bir değer giriniz.\033[0m")
            continue
        
        deneme = deneme + 1 
        

        if tahmin < sayi:
            print("\033[91mDaha büyük bir sayı ile tekrar deneyiniz.\033[0m")
        elif tahmin > sayi:
            print("\033[91mDaha küçük bir sayı ile tekrar deneyiniz.\033[0m")
        else:
            puan = max_deneme - deneme + 1
            if deneme == 1:
                puan = puan + 2
            print(f"\033[92mTebrikler! {deneme}. denemede doğru bildiniz.\nCevap:{sayi} \nPuanınız :{puan}\033[0m")

    except ValueError:
        print("\033[91mLütfen sadece sayı giriniz.\033[0m")

else:
    print(f"\033[91mHakkınız bitti.Cevap {sayi}\033[0m")

    

