fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("From:"):
        newline = line.split("@")[1].split()[0]
        fout.write(newline + "\n")
fin.close()
fout.close()