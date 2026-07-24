#periodic execution 

import schedule 
import time
import os
import sys

def RemoveDuplicate(folder):   #duplicate remove function

    print("scanning :", folder)

def main():

    if len(sys.argv) != 3:
        print("usage : py DuplicateFileRemoval.py <FolderPath> <TimeInMinutes>")
        return

    Folder = sys.argv[1]

    if not os.path.exists(Folder):
        print("invalid path")
        return
    try:

       Interval = int(sys.argv[2])

       if Interval <= 0:
        print("time interval must be greater than zero")   
        return

    except ValueError:
       print("Time Interval must be numeric")
       return

    schedule.every(Interval).minutes.do(RemoveDuplicate, Folder)

    print("Automation started...")

    while True:
       schedule.run_pending()
       time.sleep(1)

if __name__ == "__main__":
   main()


