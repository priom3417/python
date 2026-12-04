#s[start:stop:step]

s = "I am Priom Bhowmik"

# print(s[::])
# print(s[::1])
# print(s[::2])
#print(s[-8:-14:-1])
# print(s[2::])

#print(s[-14:-8:-1])


def build_csv_row(values):
    return ",".join(values)
build_csv_row(["id", 42, "Priom"])