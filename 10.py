fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("Subject"):
        newline = line.split(":",1)[1]
        if "gradebook" in newline:
            fout.write(newline + "\n")
fin.close()
fout.close()