import sys
import os
import time
import subprocess
import getpass


def helpcmd():
    print("No help for you!\nyet.")
def printworkingdir(void=0):
    print("C:\\Users\\hans.langeloh\\pygui\\\n")
    #print(os.getcwd() + "\\\n") #\\ is to add a backslash to the end
def say_hi(name = "Hans"):
    print("Hi, " + name + "\n")
def outputview(): # Not implemented yet, used to only view error when needed
    print(run.stderr)
def sysexit():
    os.system("cls")
    sys.exit()
def changewd(nextwd="../"): # needed because normal cd does not work with subprocess.run
    if "C:/" in nextwd or "C:\\" in nextwd:
        os.chdir(nextwd)
        return
    print(nextwd.encode("UTF-8"))
    os.chdir(os.getcwd() + "/" + nextwd)
commands = {"output.view": outputview, "exit_prompt": sysexit, "cd": changewd, "say_hi": say_hi, "pwd": printworkingdir, "help": helpcmd}
simple_macros = {"clear": "cls", "ls": "dir", "rm": "del"}
print("This is a custom prompt built in python, slow but easily configurable\n") # If you see this message it is needed
os.system("cls")

while True:
    prompt =  getpass.getuser() + "@" + os.environ['COMPUTERNAME'] + "\n" + os.getcwd().split("\\")[-1] + ">" # check screenshots for prompt text art
    y = input(prompt)
    requires_output = False # belongs to outputview
    for i in y.split(" "): # only replace elements of the input, so cls does not result in cdir because ls is replaced by dir
        if i in simple_macros:
            y = y.replace(i, simple_macros[i]) # replace parts of the input string that is passed to subprocess.run
            break
    if y.split(" ")[0] in commands or y in commands: # y.split(" ") is used to separate commands and flags by spaces
        if y.count(" ") > 0: # check for args
            commands[y.split(" ")[0]](y.split(" ")[1])# pass the second element of the y.split(" ") (the flag) to y.split(" ")[0], the called function
        else:
            commands[y]()
    else:
        run = subprocess.run(y, shell=True, capture_output=False) # if nothing needs to be done and the macros are implemented the input is executed as a shell command
        if run.returncode == 0 and requires_output == True: # also belongs to output.view
            print(run.stdout)
