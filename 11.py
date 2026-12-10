fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("Received:"):
        newline = line.split(" ")[1]
        if "Cyrus" in newline:
            fout.write(newline + "\n")
fin.close()
fout.close()