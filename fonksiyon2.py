from colorama import Back,Fore,Style
import fontstyle
def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc
def cikar(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc
def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc
def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

#ANA PROGRAM
text = fontstyle.apply(
    '1. sayı', 'bold/Italic/lıghtblue_ex/INVERSE/2UNDERLINE/GREEN_BG')
sayi1=int(input(text))
text2 = fontstyle.apply(
    '2. sayı', 'bold/Italic/red/INVERSE/2UNDERLINE/GREEN_BG')

sayi2=int(input(text2))
islem=input(Back.LIGHTBLACK_EX+Fore.LIGHTWHITE_EX+"""MENÜ
=========================
1-TOPLA
2-ÇIKAR
3-ÇARP
4-BÖL
=========================""")
if islem=="1":
    topla(sayi1,sayi2)
    print(sonuc)

elif islem=="2":
    cikar(sayi1,sayi2)
    print(sonuc)

elif islem=="3":
    carp(sayi1,sayi2)
    print(sonuc)

else:
    bol(sayi1,sayi2)
    print(sonuc)
