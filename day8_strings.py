# День 8 работа со строками
# Просим пользователя ввести текст 
text = input("Введите любой текст:")
# выводим текст с большими буквами
print("Verhniy registr", text.upper())
# Vivodim text malenkimi bukvami
print("nijniy registr", text.lower())
# Zamenayem probeli na nijnie podchorkivanie .replace("что_заменить", "на_что")
print("S probelami vmesto _", text.replace(" ", "_"))
# pokazivaem pervie 5 simvolov
print("Pervie 5 Simvolov:", text[:5])
# pokazivaem poslednie 5 simvolov
print("Poslednie 3 simvolov", text[-3])
