fin = open("mailbox.txt", "r")
lines = fin.readlines()
fout = open("output.txt", "w")
for line in lines:
    if line.startswith("Received:"):
        newline = line.split("[]",0)[0]
        fout.write(newline + "\n")
fin.close()
fout.close()