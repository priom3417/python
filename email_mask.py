def email_mask(email: str) -> str:
    parts = email.strip().split('@')

    if(len(parts) == 2 and parts[0] and parts[1]):
        x = parts[0][0]
        asters = 0
        last = "";
        local_len = len(parts[0])
        
        if local_len > 2:
            asters = int(local_len - 2)
        elif local_len == 2:
            asters = 1
        if(local_len > 2):
            last = parts[0][-1]

        return x + asters * "*" + last + '@' + parts[1].lower()
    else:
        return ValueError

print(email_mask("priom7854@gmail.com"))
print(email_mask("  pr@gmail.com  "))
print(email_mask("p@gmail.com"))
print(email_mask("@gmail.com"))
print(email_mask("priomdghhh@"))
print(email_mask("prio@mdghhh@"))
print(email_mask("@"))
print(email_mask("  @  "))