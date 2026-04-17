# 16. Faqat bo'shliqlardan iborat matnni tekshirish
matnlar16 = ["   ", "hello", "   world   ", "\t\n"]
result16 = list(map(lambda x: x.isspace(), matnlar16))
print("16:", result16)

# 17. Hammasi katta harf ekanligini tekshirish
matnlar17 = ["SALOM", "Python", "HELLO WORLD", "uzbek"]
result17 = list(map(str.isupper, matnlar17))
print("17:", result17)

# 18. Hammasi kichik harf ekanligini tekshirish
matnlar18 = ["salom", "Python", "hello world", "UZBEK"]
result18 = list(map(str.islower, matnlar18))
print("18:", result18)

# 19. Matnni 30 belgiga yetkazib, o'ng tomonga to'ldirish
matnlar19 = ["Python", "Hello", "Uz"]
result19 = list(map(lambda x: x.ljust(30), matnlar19))
print("19:", result19)

# 20. Matnni 25 belgiga yetkazib, chap tomonga to'ldirish
matnlar20 = ["Python", "Hello"]
result20 = list(map(lambda x: x.rjust(25), matnlar20))
print("20:", result20)

# 21. Matnni 25 belgiga yetkazib, o'ng tomonga to'ldirish
matnlar21 = ["Python", "Hello"]
result21 = list(map(lambda x: x.ljust(25), matnlar21))
print("21:", result21)

# 22. Raqamli matnni 6 xonali qilib, oldidan 0 bilan to'ldirish
matnlar22 = ["42", "7", "12345", "999999"]
result22 = list(map(lambda x: x.zfill(6), matnlar22))
print("22:", result22)

# 23. Barcha harflarni @ belgisi bilan almashtirish
matnlar23 = ["banana", "apple", "python"]
result23 = list(map(lambda x: '@' * len(x), matnlar23))   # yoki x.replace harflarni @
print("23:", result23)

# 24. "Django" so'zining indeksini topish
matnlar24 = ["Men Python va Django o'rganaman", "Django framework", "Python Django"]
result24 = list(map(lambda x: x.find("Django"), matnlar24))
print("24:", result24)

# 25. "yaxshi" so'zi bor yoki yo'qligini tekshirish
matnlar25 = ["Bugun havo yaxshi", "Havo yomon", "Yaxshi kun"]
result25 = list(map(lambda x: "yaxshi" in x.lower(), matnlar25))
print("25:", result25)

# 26. Matndagi so'zlar sonini hisoblash
matnlar26 = ["Men Python o'rganaman", "Hello world", "Bir ikki uch to'rt"]
result26 = list(map(lambda x: len(x.split()), matnlar26))
print("26:", result26)

# 27. Birinchi va oxirgi harfni katta qilish
matnlar27 = ["python", "hello", "uzbekistan"]
result27 = list(map(lambda x: x[0].upper() + x[1:-1] + x[-1].upper() if len(x) > 1 else x.upper(), matnlar27))
print("27:", result27)

# 28. Barcha bo'shliqlarni olib tashlash
matnlar28 = ["Men Python o'rganaman", "Hello   World", "  Python  is  great  "]
result28 = list(map(lambda x: x.replace(" ", ""), matnlar28))
print("28:", result28)

# 29. Birinchi "salom" so'zini olib tashlash
matnlar29 = ["salom salom dunyo", "salom hello salom", "hi salom"]
result29 = list(map(lambda x: x.replace("salom", "", 1).strip(), matnlar29))
print("29:", result29)

# 30. "salom" so'zining oxirgi indeksini topish
matnlar30 = ["salom dunyo salom", "salom hello salom salom", "hello world"]
result30 = list(map(lambda x: x.rfind("salom"), matnlar30))
print("30:", result30)
