def email_mask(email: str) -> str:
    parts = email.strip().split('@')

    if len(parts) == 2 and parts[0] and parts[1]:
        local = parts[0]
        domain = parts[1]
        asters = 0
        last = ""
        if len(local) == 2:
            asters = 1
        elif len(local) > 2:
            asters = len(local[1:-1])
            last = local[-1]
        
        return local[0] + asters * "*" + last + '@' + domain.lower()
    else:
        raise ValueError(f"Invalid email: {email}")

print(email_mask("priom7854@gmail.com"))
print(email_mask("  pr@gmail.com  "))
print(email_mask("p@gmail.com"))
#print(email_mask("@gmail.com"))
print(email_mask("priomdghhh@kk.com"))
print(email_mask("prio@hhhh"))
#print(email_mask("@"))
#print(email_mask("  @  "))