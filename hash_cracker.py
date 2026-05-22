import hashlib
import datetime as dt

file = input("Enter path to file: ")
hashv = input("Enter hash: ")

found = False
start = dt.datetime.now()


with open(file, "rb") as wordlist:
    for word in wordlist:
        if len(hashv) == 32:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.md5(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: MD5")
                found = True
                break
        
        if len(hashv) == 40:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.sha1(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: SHA-1")
                found = True
                break

        if len(hashv) == 56:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.sha224(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: SHA-224")
                found = True
                break

        if len(hashv) == 64:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.sha256(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: SHA-256")
                found = True
                break
        
        if len(hashv) == 96:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.sha384(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: SHA-384")
                found = True
                break
        
        if len(hashv) == 128:
            cleanb = word.strip()
            clean = cleanb.decode(errors="ignore")
            hashedword = hashlib.sha512(cleanb).hexdigest()
            if hashedword == hashv:
                print(f"Successfully cracked: {hashv}")
                print(f"Word: {clean}")
                print("Hash Algortihm or Format: SHA-512")
                found = True
                break

if not found:
    print("The word is not in the wordlist")

end = dt.datetime.now()
total = end - start
print("Total time:",total)

print("")
print("Made by the genius Mayowa")
