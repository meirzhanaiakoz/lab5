fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("Date:"):
        if "-" in line.split()[1]:
            newline = line.split(",")[1].split(")")[0]
            fout.write(newline + "\n")
        else:
            line = line.split(",")[1].split(")")[0]
fin.close()
fout.close()