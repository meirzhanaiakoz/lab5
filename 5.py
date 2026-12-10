fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("X-DSPAM-Confidence"):
        newline = line.split("@")[0].split()[1]
        fout.write(newline + "\n")
fin.close()
fout.close()