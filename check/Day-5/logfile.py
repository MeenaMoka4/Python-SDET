with open("samplelogfile.log","r") as file:
    for line in file:
        if "INFO" in line:
            print("Failure Log found")
            print(line.strip())
print("================================================================")