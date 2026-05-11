from cryptography.fernet import Fernet


pwd=input("enter Master password password")


def write_key():
    key = Fernet.generate_key()
    with open('key.txt', 'wb') as f:
        f.write(key)

def view():
    with open('password.txt','r') as file:
         for line in file.readlines():
            data=line.rstrip()
            user,password=data.split("|")
            print("Username:",user, "|  Password:",password)





def add():

    name=input("Account Name: ")
    pwd=input("Account Password: ")
    with open("password.txt","a") as file:
          file.write(name + "|" + pwd + "\n")






while True:
  mode = input("Would you like to add a new password or View Existing one(view or add),Press q to quit?").lower()
  if mode == "q":
      break
  if mode=="add":
    add()
    print("enter new password")
    new_password=input()
  elif mode=="view":
      view()
  else:
      print("Invalid input")
      continue


