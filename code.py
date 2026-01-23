#code for the project
from cryptography.fernet import Fernet
import os

def key(filename="encrypted.key"):
    key= Fernet.generate_key()
    with open(filename, "wb") as key_file:
        key_file.write(key)

    print(filename)

def load_key(filename="encrypted.key"):
    return open(filename, "rb").read()

def encrypt(input_file,filename="encrypted.key"):
    key = load_key(filename)
    fernet= Fernet(key)

    with open(input_file, "rb") as file:
        file_data=file.read()
        

    encrypted_data = fernet.encrypt(file_data)

    encrypted_file = input_file+".encrypted"
    with open(encrypted_file,"wb")as file:
        file.write(encrypted_data)

    print(input_file)

def decrypt(encrypted_file,filename="encrypted.key"):
    key =load_key(filename)
    fernet=Fernet(key)

    with open(encrypted_file,"rb") as file:
        encrypted_data=file.read()

        decrypted_data=fernet.decrypt(encrypted_data)
        decrypted_file=encrypted_file.replace(".encrypted",".decrypted")
        
        with open(decrypted_file,"wb") as file:
            file.write(decrypted_data)
        print(decrypted_file)

def main():
    print("1.Generate key")
    print("2.Encrypt key")
    print("3.Decrypt key")
    choice=input("choose from 1/2/3")

    if choice=="1":
        filename=input("enter key name")
        key(filename)

    elif choice=="2":
        input_file=input("enter file path")
        filename=input("enter key name")
        encrypt(input_file,filename)
    
    elif choice=="3":
        encrypted_file=input("enter encrypted file path")
        filename=input("enter key name")
        decrypt(encrypted_file,filename)
    else:
        print("invalid choice")

if __name__=="__main__":
    main()
