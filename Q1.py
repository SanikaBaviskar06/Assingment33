#Accept Directory Name Accept the absolute path of a directory from the user through the command line?

import os
import sys

def DisplayHelp():
    print("usage : python Duplicate File Removal.py <Directory_Path> ")
    print("Example :python Duplicate File Removal.py c:\\users\\admin\\documents")

def scandirectory(dirname):

    filelist = []

    for FolderName, SubFolder, Files in os.walk(dirname):
        for file in Files:
            filelist.append(os.path.join(FolderName, file))

    return filelist


def main():

    if len(sys.argv) != 2:
        DisplayHelp()
        return

    dirname = sys.argv[1]

    if not os.path.exists(dirname):
        print("directory does not exits")
        return

    Files = scandirectory(dirname)

    print("total files :", len(Files))

if __name__ == "__main__":
    main()

#py Q1.py D:\Demo