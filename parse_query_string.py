# "?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api"
# → {'page': '2', 'tags': ['py', 'web', 'api'], 'q': 'hello world!', 'flag': ''}
# ""  → {}

from urllib.parse import unquote_plus

def parse_query(qs: str) -> dict[str, str | list[str]]:

    result: dict[str, str | list[str]] = {}

    for s in qs.strip().removeprefix("?").split("&"):
        key, _, value = s.partition("=")
        key, value = unquote_plus(key), unquote_plus(value)

        if not key:
            continue
        else:
            if key in result and isinstance(result[key], list):
                result[key].append(value)
            elif key in result:
                result[key] = [result[key], value]
            else:
                result[key] = value

    return result



print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api&q%20x=1"))
print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api?   "))
print(parse_query(""))
print(parse_query("?&abc=?"))
print(parse_query("abc=?"))
print(parse_query("?abc=???&abc=&"))