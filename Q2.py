#Identify Duplicate Files Calculate the checksum of every file using an appropriate hashing algorithm such as MD5 or SHA-256. Files having the same checksum should be considered duplicates?

import os 
import hashlib

def getchecksum(filename):
    fobj = open(filename, "rb")
    data = fobj.read()
    fobj.close()

    return hashlib.md5(data).hexdiges()

def removeduplicate(folder):

    checksum = {}

    log = open("duplicatelog.txt", "a")

    for path,dirs,files in os.walk(folder):

        for file in files:

            filename = os.path.join(path, file)

            try:

                value = getchecksum(filename)

                if value in checksum:
                    os.remove(filename)
                    log.write("deleted :" + filename + "\n")
                else:
                    checksum[value] = filename

            except Exception as e:
                log.write("error :" + str(e) + "\n")

    log.close()

def main():

    folder = input("enter folder path :")

    if os.path.exists(folder):
        removeduplicate(folder)
    else:
        print("invalid path")


if __name__ == "__main__":
    main()


#D:\Demo run