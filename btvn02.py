import string

n = "VOTHIKIMHOA"
k = 4
char = ""
alphabet = list(string.ascii_uppercase)

for i in n:
    for j in range(len(alphabet)):
        if i == alphabet[j]:
            char += alphabet[(j + k) % len(alphabet)]

print("Chuoi goc :", n)
print("Ma hoa    :", char)



