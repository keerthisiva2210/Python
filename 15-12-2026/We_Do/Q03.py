str=input("Enter the string: ")
vow=str.count("a")+str.count("e")+str.count("i")+str.count("o")+str.count("u")
print("Number of vowels: ",vow)
length=len(str)
if str.isalpha():
    print("Number of consonants: ",length-vow)