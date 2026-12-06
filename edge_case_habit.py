def truncate(text: str | None, limit: int | None = None) -> str:
    if not isinstance(text, str) or text is None or (limit is not None and (not isinstance(limit, int) or limit < 0)):
        raise ValueError("Invalid!")
    limit = 10 if limit is None else limit

    if len(text) <= limit:
        return text
    else:
        return text[:limit]


#truncate(0)
#truncate("")
#truncate("", "aa")
#truncate("abc", -1)
#print(truncate("abc", 0))
#print(truncate("abc"))
#print(truncate("abc", 2))