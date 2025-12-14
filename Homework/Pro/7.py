# Создайте в директории /content папку my_folder и запишите в ней 10 файлов.
import os
from enum import Enum
from datetime import datetime
import stat

class WriteToFileOption(Enum):
    # creates a new file or overwrites an existing one
    rewrite = "w"
    # append to an existing file
    append = "a"

def writeToFile(dirPath: str, filePath: str, content: str, mode: WriteToFileOption):
    fullFilePath = os.path.join(dirPath, filePath)
    
    with open(fullFilePath, mode.value) as file:
        file.write(content)

def writeToFiles(dirPath: str, numberOfFiles: int):
    filePaths = ["file_" + str(i) + ".txt" for i in range(numberOfFiles + 1)]

    for filePath in filePaths:
        content = "\n" + str(datetime.now())
        writeToFile(dirPath, filePath, content, WriteToFileOption.append)

currentDir = os.getcwd()

if not os.access(currentDir, os.W_OK):
    try:
        os.chmod(currentDir, stat.S_IREAD | stat.S_IWRITE | stat.S_IEXEC)
        print(f"Permissions of '{currentDir}' changed to allow writing.")
    except OSError as error:
        print(f"Could not change permissions: {error}")

dirName = "content"
dirPath = os.path.join(currentDir, dirName)

try:
    os.mkdir(dirPath)
    os.chdir(dirPath)
    writeToFiles(dirPath, 10)
except FileExistsError: # папка с именем content уже создана
    os.chdir(dirPath)
    writeToFiles(dirPath, 10)
except OSError as error:
    print(f"Can't make directory at {dirPath}")