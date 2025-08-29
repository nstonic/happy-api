import re


lines = []
with open("types.p") as file:
    for line in file:
        if r := re.search(r"Optional\[[a-zA-Z\[\]]*]*]", line):
            start = r.start()
            end = r.end()
            line = line[:start] + line[start + 9:end - 1] + " | None" + line[end:]
        lines.append(line)

with open("api_types.py", "w") as file:
    file.write("".join(lines))
