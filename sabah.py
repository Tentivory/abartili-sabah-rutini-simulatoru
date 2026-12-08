#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Sabah Rutini Simülatörü
Gerçekten çalışır. Gerçekten komik. Gerçekten gereksiz.
"""

import time
import random

def alarm_ertele():
    print("🔔 ALARM ÇALIYOR! ")
    for i in range(1, 18):
        print(f"   Erteleme {i}/17... 5 dakika daha uyuyayım.")
        time.sleep(0.3)
    print("\n❌ Alarm artık çalmıyor. Sen kazandın. Yatak da kazandı.")

def dis_fircala():
    print("\n🦷 Diş fırçalama zamanı...")
    krizler = [
        "Bu dişler gerçekten benim mi?",
        "Fırça varoluşun anlamsızlığını simgeliyor.",
        "Neden fırçalıyorum ki? Yine kirlenecek.",
        "Diş macunu kapitalizmin en büyük icadı mı?"
    ]
    for _ in range(4):
        print(f"   {random.choice(krizler)}")
        time.sleep(0.5)
    print("✅ Dişler fırçalandı. Ruhun değil.")

def kahve_demle():
    print("\n☕ Kahve demleniyor... Kuantum seviyesinde.")
    adimlar = [
        "Su ısınıyor (ama fazla ısınmasın diye endişeleniyorum)",
        "Kahve ölçülüyor (tam 13.7 gram, çünkü bilim)",
        "Dökülüyor (spiral şeklinde, yoksa lezzet kaçar)",
        "Bekleniyor (4 dakika 37 saniye, milisaniyesine kadar)"
    ]
    for adim in adimlar:
        print(f"   → {adim}")
        time.sleep(0.7)
    print("👌 Kahve hazır. Şimdi 20 dakika soğumasını bekleyeceksin.")

def cikis():
    print("\n🚶 Evden çıkma denemesi...")
    print("   Anahtarlar kayıp. 3 dakika aranıyor.")
    time.sleep(1)
    print("   Bulundu! Ama cüzdan yok.")
    time.sleep(0.5)
    print("   Cüzdan bulundu. Telefon şarjda kaldı.")
    print("\n🎉 SABAH RUTİNİ TAMAMLANDI!")
    print("Toplam süre: 47 dakika. Gerçek hayatta 3 saat.")

if __name__ == "__main__":
    print("=" * 50)
    print("   ABARTILI SABAH RUTİNİ SİMÜLATÖRÜ v1.0")
    print("   Grok tarafından abartılarak üretildi")
    print("=" * 50)
    alarm_ertele()
    dis_fircala()
    kahve_demle()
    cikis()
    print("\n✨ İyi günler! Ya da en azından idare eder günler.")
