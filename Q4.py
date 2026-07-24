#create log file

import os 
import datetime

def createlogdirectory():

    foldername = "Marvellous"

    if not os.path.exists(foldername):
        os.mkdir(foldername)

    return foldername

#create log file

def createlogfile(foldername):

    time = datetime.datetime.now().strftime("%d_%m_%Y_%H_%M_%S")

    logname = "duplicateremovellog_"  + time + ".log"

    logpath = os.path.join(foldername , logname)

    log = open(logpath, "a")

    return log


def main():

    folder = input("Enter Folder path :")

    logfolder = createlogdirectory()

    Log = createlogfile(logfolder)

    Log.write("=====================================\n")
    Log.write("Duplicate File Removal Log\n")
    Log.write("=====================================\n")
    Log.write("Starting Time : " + str(datetime.datetime.now()) + "\n")
    Log.write("Directory Scanned : " + folder + "\n")
    Log.write("Completion Time : " + str(datetime.datetime.now()) + "\n")
    Log.write("Total Files Scanned : 0\n")
    Log.write("Total Duplicate Files Found : 0\n")
    Log.write("Total Duplicate Files Deleted : 0\n")
    Log.write("Deleted Files : None\n")
    Log.write("Checksum Values : None\n")
    Log.write("Errors : None\n")
    Log.write("Email Status : Pending\n")
    Log.write("=====================================\n")

    Log.close()

if __name__ == "__main__":
    main()

#run==C:\Users\umesh\OneDrive\Desktop\Demo