import hashlib

algo = input("Enter algortihm to be used: ").lower()
word = input("Enter word: ")
if algo == "md5":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.md5(wordb).hexdigest()
    print(hashedword)

elif algo == "sha1":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.sha1(wordb).hexdigest()
    print(hashedword)

elif algo == "sha224":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.sha224(wordb).hexdigest()
    print(hashedword)

elif algo == "sha256":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.sha256(wordb).hexdigest()
    print(hashedword)

elif algo == "sha384":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.sha384(wordb).hexdigest()
    print(hashedword)

elif algo == "sha512":
    wordb = word.encode(errors="ignore")
    hashedword = hashlib.sha512(wordb).hexdigest()
    print(hashedword)

else:
    print("Error: That algorithm does not exist or is not supported")



