# Welcome message
print("Server Usage Report")
print("-------------------")

# Open the file
file = open("data/server_usage.txt", "r")

servers = []
usages = []

# Read each line
for line in file:
    line = line.strip()

    if line == "":
        continue

    server, usage = line.split(",")

    usage = int(usage)

    servers.append(server)
    usages.append(usage)

file.close()

# Count the number of servers
print("Number of servers:", len(servers))
print()

# Print each server and its usage
for i in range(len(servers)):
    print(servers[i], "-", usages[i], "%")

    # Warn if usage is over 80%
    if usages[i] > 80:
        print("WARNING:", servers[i], "usage is over 80%!")

print()

# Calculate the average usage
average = sum(usages) / len(usages)
print("Average usage:", round(average, 2), "%")

# Find the highest usage
highest = max(usages)
highest_server = servers[usages.index(highest)]
print("Highest usage:", highest_server, "-", highest, "%")

# Find the lowest usage
lowest = min(usages)
lowest_server = servers[usages.index(lowest)]
print("Lowest usage:", lowest_server, "-", lowest, "%")
