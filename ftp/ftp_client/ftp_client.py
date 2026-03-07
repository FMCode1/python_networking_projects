from ftplib import FTP
import os

ftp = FTP()
ftp.connect("127.0.0.1",2121)

ftp.login("feechi","54321")

print("Well aren't you going to welcome me?")
# request for welcome message from server
print(ftp.getwelcome())

print("First of all, I'd like to know where you're working in.")
print(ftp.sendcmd("PWD"))

print("Now, tell me what files are next to you.")
print(ftp.nlst())

# Sending files to the server
print("So, I'd like to get to know you better. Here's a writeup about me, feel free to send one back of you")
bin_file = "about_client.txt"

# try to open the bin_file in read and binary mode
try:
    with open(bin_file, "rb") as f:

        # send the file to the server using storbinary method
        ftp.storbinary(f"STOR {bin_file}", f)

    print("File uploaded successfully!")

except Exception as e:
    print(f"There was an error sending the file to the server: {e}")


print("I see you got the file I sent you.")

# Mistake: I accidentally deleted the file I sent to the server. Can you please send it back to me? The filename is: about_client.txt
if os.path.exists(bin_file):
    os.remove(bin_file)
    print(f" I mistakenly deleted the file. Can you please send it back to me. The filename is: {bin_file}")
else:
    print(f"{bin_file} does not exist.")

# retrieve the file from the server using retrbinary method
try:
    with open(bin_file, "wb") as f:
        ftp.retrbinary(f"RETR {bin_file}", f.write)

except Exception as e:
    print(f"There was an error retrieving the file from the server: {e}")

ftp.quit()