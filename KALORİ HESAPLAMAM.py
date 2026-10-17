def kalori_ihtiyaci_hesapla(kilo, boy, yas, cinsiyet, aktivite):
    
    if cinsiyet.lower() == "erkek":
        bmr = 10 * kilo + 6.25 * boy - 5 * yas + 5
    else:
        bmr = 10 * kilo + 6.25 * boy - 5 * yas - 161

    
    aktiviteler = {
        "düşük": 1.2,
        "orta": 1.55,
        "yüksek": 1.9
    }

    return bmr * aktiviteler.get(aktivite.lower(), 1.2)


print("Kalori İhtiyacı Hesaplama Programı")
kilo = float(input("Kilonuzu giriniz (kg): "))
boy = float(input("Boyunuzu giriniz (cm): "))
yas = int(input("Yaşınızı giriniz: "))
cinsiyet = input("Cinsiyet (erkek/kadın): ")
aktivite = input("Aktivite düzeyi (düşük/orta/yüksek): ")

sonuc = kalori_ihtiyaci_hesapla(kilo, boy, yas, cinsiyet, aktivite)
print(f"Günlük ortalama kalori ihtiyacınız: {int(sonuc)} kcal")
