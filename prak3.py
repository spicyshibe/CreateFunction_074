#1 
def konversi_suhu(value, suhu):
    if suhu == 'C':
        #mengonversi celcius ke fahrenheit
        return (value * 9/5) + 32
    elif suhu == 'F':
        #mengonversi fahrenheit ke celcius
        return (value - 32) * 5/9
    else:
        raise ValueError("Suhu tidak valid. Gunakan" \
        " 'C' untuk Celcius atau 'F' untuk Fahrenheit.")
print(konversi_suhu(200, 'C'))
print(konversi_suhu(38, 'F'))

#2
luas_lingkaran = lambda jari_jari: 3.14 * (jari_jari ** 2)

n = float(input("masukkan nilai jari-jari lingkaran: "))

print("luas lingkaran dengan jari jari", n, "adalah:",
      luas_lingkaran(n))