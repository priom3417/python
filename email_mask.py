def email_mask(email: str) -> str:
    local, sep, domain = email.strip().partition('@')

    if not local or not sep or not domain or '@' in domain:
        raise ValueError(f"Invalid email: {email!r}")

    if len(local) <= 2:
        return f"{local[0]}{'*' * (len(local) - 1)}{sep}{domain.lower()}"
    else:
        return f"{local[0]}{'*' * len(local[1:-1])}{local[-1:]}{sep}{domain.lower()}"

print(email_mask("  pr@gmail.com  "))
print(email_mask("p@gmail.com"))
print(email_mask("priom7854@gmail.com"))

try:
    print(email_mask("@qqqqqqqqqqqqq"))
except ValueError as e:
    print(e)

# 
# print(email_mask("  pr@gmail.com  "))
# print(email_mask("p@gmail.com"))
# #print(email_mask("@gmail.com"))
# print(email_mask("priomdghhh@kk.com"))
# print(email_mask("prio@hhhh"))
# #print(email_mask("@"))
# #print(email_mask("  @  "))