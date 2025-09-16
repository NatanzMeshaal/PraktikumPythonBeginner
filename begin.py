import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


a

type(a)

#contoh salah
type(b)

a = 3

a = a + 4

a

### string
contoh_teks = 'halo semua'
type(contoh_teks)

### list (utk menyimpan)
contoh_teks = [1,2,3,4,5,6]
type(contoh_teks)

contoh_list_kedua = ['a', 'b', 'c', 'd', 'e']

contoh_list_kedua[3]

#contoh salah
contoh_list_kedua[5]

contoh_teks

contoh_teks.append('abc')

contoh_teks

contoh_list = [[1,2,3,4,5], 'a', 'b', 77]

contoh_list[0][1]

### set himpunan

contoh_set = set(['d', 'i', 'b', 'i', 'm', 'b', 'i', 'n', 'g'])

contoh_set

#contoh salah
contoh_set[0]

daftar_harga = {'apel': 5000, 'jeruk': 8500, 'mangga':7800, 'duku':6500}

daftar_harga['mangga']

list(daftar_harga.keys())

list(daftar_harga.values())

daftar_harga = {
    'apel': 5000,
    'jeruk': 8500,
    'mangga': 7800,
    'duku': 6500,
}

list_harga = [daftar_harga[x] for x in buah_belanjaan]
list_harga

total_harga = sum(list_harga)
total_harga

dictionary = {'Apple': ['iphone 11', 'Airpods', 'MAcbook Pro'],
            'Samsung': ['Galaxy Note 10', 'Galaxy S9', 'Galaxy Watch'],
            'Sony': ['Xperia 1', 'Xperia 2', 'Xperia 3']}

dictionary['Apple'][2] #memanggil macbook pro (0,1,2)

#printing
1+2
2+3
3+4

print(1+2)
print(2+3)
print(3+4)

nama='Steven'
print(f'Nama peserta adalah {nama}. Peserta tersebut telah tercatat')

nilai_1 = 90
nilai_2 = 100
nilai_3 = 80

print(f'Rata-rata nilai: {(nilai_1 + nilai_2 + nilai_3/3)} poin.')

buah_belanjaan #memunculkan data

len(buah_belanjaan) #memunculkan jumlah

def luas_keliling(panjang,lebar):
    luas=panjang*lebarkeliling = 2* (panjang+lebar)
    return luas, luas, keliling

luas_keliling(10,5)

luas_keliling(10,5)[0]

jwb_luas, jwb_keliling=luas_keliling(7,4)

print(jwb_luas)
print(jwb_keliling)

def luas_keliling(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)

    print('luas persegi panjang:', luas)
    print('keliling persegi panjang:', keliling)

    luas_keliling(9, 5)

#contoh lain------------------------------------
def luas_keliling(panjang, lebar):
    luas = panjang * lebar
    keliling = 2*(panjang + lebar)

    print('luas persegi panjang:', luas)
    print('keliling persegi panjang:', keliling)

    return luas, keliling

jwb_luas, jwb_keliling = luas_keliling(9,5)

print(jwb_luas)

#---
def luas_keliling(panjang, lebar):
    if panjang<lebar:
        lebar, panjang = panjang, lebarprint('Waduh! kok panjang lebih pendek daripada lebar?? kita switch aja yakk!')
    else:
        pass

    luas + panjang * lebar
    keliling = 2 * (panjang+lebar)

    print(f'luaspersegi panjang yang memiliki panjang {panjang} dan lebar {lebar} adalah {luas}')
    print(f'keliling persegi panjang yang memiliki panjang {panjang} dan lebar {lebar} adalah {keliling}')

    return luas, keliling

luas_keliling(9,10)

#Method
list_contoh = [1,2,3,4,5,6]

list_contoh.append(8)

list_contoh

#contoh salah
new_set = {1,2,3,4,5}

new_set.append(6)

new_set.add(6)
new_set

#looping
list_loop = {'Aldo', 'budi', 'Cindy', 'Dilan', 'Ed sheeran'}

for x in list_loop:
    print('nama peserta:', x)

nama = 'abc'

for u in range(10):
    print(nama)

#if else
nilai = 80

if nilai > 70:
    print('lulus')
else:
    print('Tidak lulus')

#teks and indexing
teks='SMK Telkom Malang'

teks[1:5]

teks[-5:1]

teks.split(' ')

text = 'coding-dengan-python'
text.split('-')

#------------------------------------------