import math

def luas_persegi(sisi):
    return sisi * sisi

def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi

def luas_lingkaran(jari_jari):
    return math.pi * jari_jari * jari_jari

def luas_jajargenjang(alas, tinggi):
    return alas * tinggi

def luas_trapesium(sisi_a, sisi_b, tinggi): 
    return 0.5 * (sisi_a + sisi_b) * tinggi