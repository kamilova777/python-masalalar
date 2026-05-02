# # 1-masala
# print("""
# Twinkle, twinkle, little star,
# 	How I wonder what you are!
# 		Up above the world so high,
# 		Like a diamond in the sky.
# Twinkle, twinkle, little star,
# 	How I wonder what you are""")
#
# # 2-masala
# import  sys
# print("Python vertion")
# print(sys.version)
#
# print("Vertion info ")
# print(sys.version_info)
from os.path import split

# # 3-masala
# import datetime
#
# now= datetime.datetime.now()
# print("Hozirgi vaqt: ")
# print(now.strftime("%Y-%m-%d %H:%M:%S"))
#
# # 4-masala
# from math import pi
#
# r= float(input(("Radiusini kiriting: ")))
#
# maydon=pi*r**2
#
# print(f"Maydon: {maydon}")

# 5-masala
#
# ism=input("Ismingizni kiriting: ")
# familiya=input("Familiyangizni kiriting: ")
# print(familiya,  ism)
#
#
# # 6-masala
#
# sonlar=input("Vergul bilan ajratilgan sonlarni kiriting: ")
# sonlar=list(sonlar)
# print(sonlar)
# sonlar=tuple(sonlar)
# print(sonlar)

# # 7-masala
# filenomi=input("File nomini kiriting: ")
# f_extns= filenomi.split(".")
# print(f_extns[-1])

# 8-masala
# ranglar_royxati=["Qizil","Yashil","Oq" ,"Qora"]
# print(ranglar_royxati[0])
# print(ranglar_royxati[-1])
#
# # 9-masala
# imtixon_vaxti=(11,12,2014)
#
# print(f"Imtixon sanasi: {imtixon_vaxti[0]}/{imtixon_vaxti[1]}/{imtixon_vaxti[-1]}")

# 10-masala
n=input("n kiriting: ")
natija=int(n)+int(n*2)+int(n*3)
print(natija)