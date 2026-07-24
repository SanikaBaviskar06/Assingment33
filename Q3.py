#Create Log Directory Create a directory named?

import os
def CreateLogDirectory():

    foldername = "marvellous"

    if not os.path.exists(foldername):
        os.makedirs(foldername)

    return foldername

def main():


    LogFolder = CreateLogDirectory()

    print("Log Folder :", LogFolder)

if __name__ == "__main__":
    main()