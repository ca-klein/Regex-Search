
# AIST 2120: Programming Assignment 4
# 10/15/2021

print('--------------------------------------'.center(60))
print('---           AIST 2120            ---'.center(60))
print('---   Programming Assignment 4    ---'.center(60))
print('--------------------------------------'.center(60))
print()


print("**** Welcome to Regexinator Plus ****".center(60))
print()

print("After you give me input and output file names, I'll take care of the rest.")
print()

# **********************************************************************

input_file = input("Enter the input filename, including file extension: ")
print("Input file name is " + input_file + ".")
print()

output_file = input("Enter the output filename, including file extension: ")
print("Output file name is " + output_file + ".")
print()

print('----------------------------------'.center(60))
print('---  Regexinator Plus Engaged  ---'.center(60))
print('----------------------------------'.center(60))
# **********************************************************************


info = open(input_file, "r")
output = open(output_file, "w")


# **********************************************************************
                            #Main Program
# **********************************************************************

import re,os,sys,zipfile

dateReg = re.compile(r'[\d]{1,2}\/[\d]{1,2}\/[\d]{4}')

emailReg = re.compile(r"[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]{3}")

phoneReg = re.compile((r'''\([\d]{3}\)|[\d]{3} #Finds (XXX) and XXX format 
                      [-]{1}
                      [\d]{3}
                      -
                      [\d]{4}'''),re.VERBOSE)

# **********************************************************************

matchlist = [] #list to store other regex list
emailList = [] 
dateList = []
phoneList = []
temp = []
empty_string = ''

# **********************************************************************

for line in info:   #Info refers to input file provided by user
    temp.append(line)

data = empty_string.join(temp) #Converts input file into one long string


# **********************************************************************

matchObject = emailReg.findall(data)

for match in matchObject:
    emailList.append(match)

print()
print('Emails:')
print(emailList)
print()

if emailList != []:
    matchlist.append(emailList)
    
#--------------------------------------------------------------------------
# Finds Phone numbers using the (xxx)-xxx-xxxx format 

matchObject = phoneReg.findall(data)

for match in matchObject:
    phoneList.append(match)

print()
print('Phone numbers:')
print(phoneList)
print()

#--------------------------------------------------------------------------
#Finds Dates from pyperclip using only the XX/XX/XXX format

matchObject = dateReg.findall(data)

for match in matchObject:
    dateList.append(match)
 
print()
print('Dates:')
print(dateList)
print()

copy = []

for x in phoneList:
    copy.append(x)

for x in dateList:
    copy.append(x)

for x in emailList:
    copy.append(x)


for match in copy:
    str(match)
    output.write(match+"\n")



print("Matches found in the input document have been saved to " + output_file + ".")

#--------------------------------------------------------------------------

contact_archive = zipfile.ZipFile("contact_archive.zip", "w")
output.close()
contact_archive.write(output_file)
print()

print("The output document have been archived in contact_archive.")

#--------------------------------------------------------------------------

info.close()
contact_archive.close()

#--------------------------------------------------------------------------

print()
print('--------------------------------'.center(60))
print('---       End Exercise       ---'.center(60))
print('--------------------------------'.center(60))
print()

#--------------------------------------------------------------------------

user_exit = input("Press enter to exit: ")

if user_exit == "":
    sys.exit()
