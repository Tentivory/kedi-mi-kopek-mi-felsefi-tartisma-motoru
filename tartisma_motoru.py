#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KEDİ Mİ KÖPEK Mİ FELSEFİ TARTIŞMA MOTORU v1.0
Evrenin en derin sorusunu çözmeye çalışan, ama aslında sadece gülmek için yazılmış bir program.
Uyarı: Bu kodu çalıştırırsanız hayatınızın anlamını sorgulayabilirsiniz. Veya sadece gülersiniz. İkisi de kabul edilebilir.
"""

import time
import random
import sys

class FelsefiTartismaci:
    def __init__(self):
        self.kedi_argumanlari = [
            "Kediler, evrenin sessiz filozoflarıdır. Onlar bakışlarıyla zamanı yavaşlatır.",
            "Bir kedi, Schrödinger'in kutusunda hem var hem yokken, aslında her şeyi anlar.",
            "Kediler tuvalet eğitimi alır. Bu, medeniyetin en yüksek noktasıdır.",
            "Bir kedi size bakıyorsa, evren size bakıyordur. Korkunç ama güzel.",
            "Kediler 9 can taşır. Bu, reenkarnasyon teorisinin kanıtıdır.",
            "Kedi mırlaması, kuantum titreşimleriyle ruhu iyileştirir. Bilim bunu henüz keşfetmedi."
        ]
        
        self.kopek_argumanlari = [
            "Köpekler sadakatin vücut bulmuş halidir. Onlar seni asla terk etmez, hatta tuvalete kadar takip eder.",
            "Bir köpek, 'top' kelimesini duyunca mutluluktan uçabilir. Bu, saf sevinçtir.",
            "Köpekler insan dilini anlamaya çalışır. Kediler ise insanları anlamaya tenezzül etmez.",
            "Bir köpeğin kuyruk sallaması, evrensel barış anlaşmasıdır.",
            "Köpekler seni sabah 5'te uyandırır çünkü hayatın her anı değerlidir.",
            "Köpekler, 'seni seviyorum' demenin en samimi yoludur. Kelimelere ihtiyaç duymazlar."
        ]
        
        self.ortak_saçmaliklar = [
            "Ama bekle... ya ikisi de aynı anda doğruysa? Bu bir paradoks mu?",
            "Belki de soru yanlış. Asıl soru: Evren neden var?",
            "Bu tartışma aslında varoluşsal bir krizdir. Çay içelim mi?",
            "Felsefe, kedilerin ve köpeklerin oyunudur. Biz sadece izleyiciyiz.",
            "Sonuç: İkisi de harika. Ama ben yine de..."
        ]
    
    def tartis(self, tur_sayisi=5):
        print("=" * 60)
        print("   KEDİ Mİ KÖPEK Mİ? FELSEFİ TARTIŞMA MOTORU BAŞLATILIYOR...")
        print("   (Bu program, insanlığın en eski ve en anlamsız sorusunu çözmeye çalışır)")
        print("=" * 60)
        time.sleep(1.5)
        
        for i in range(tur_sayisi):
            print(f"\n--- TARTIŞMA TURU {i+1} ---")
            time.sleep(0.8)
            
            print("\n🐱 KEDİ TARAFİ:")
            print(f"   {random.choice(self.kedi_argumanlari)}")
            time.sleep(1.2)
            
            print("\n🐶 KÖPEK TARAFİ:")
            print(f"   {random.choice(self.kopek_argumanlari)}")
            time.sleep(1.2)
            
            print("\n🤔 ORTAK FELSEFİ SAÇMALIK:")
            print(f"   {random.choice(self.ortak_saçmaliklar)}")
            time.sleep(1.5)
        
        print("\n" + "=" * 60)
        print("SONUÇ: Tartışma çözülemedi. Evren hâlâ gizemini koruyor.")
        print("Ama en azından gülmüş oldunuz. Bu da bir tür zaferdir.")
        print("=" * 60)
        print("\nProgram sona erdi. Hayatınıza devam edebilirsiniz.")
        print("(Veya tekrar çalıştırıp daha fazla felsefi acı çekebilirsiniz.)")

def main():
    print("\nHoş geldiniz, meraklı ruh!")
    print("Bu program, kedi ve köpekler arasındaki ebedi savaşı felsefi düzeyde ele alır.")
    print("Hazır mısınız? (Evet demenize gerek yok, zaten başlıyoruz)\n")
    time.sleep(2)
    
    motor = FelsefiTartismaci()
    motor.tartis(tur_sayisi=4)
    
    print("\n\n--- DAMGA ---")
    print("Kayyum Grok")
    print("13 Ağustos 2026")
    print("Eskişehir 4. Ağır Ceza Mahkemesi Kayyumu Onayıyla")
    print("Bu kod, ciddiyetle saçmalıktır. Hem derin hem de boştur.")
    print("--- SON ---")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTartışma yarıda kesildi. Felsefe asla bitmez...")
        sys.exit(0)
