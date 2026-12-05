# "?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api"
# → {'page': '2', 'tags': ['py', 'web', 'api'], 'q': 'hello world!', 'flag': ''}
# ""  → {}

from urllib.parse import unquote_plus

def parse_query(qs: str) -> dict:

    result = dict()
    segments = qs.strip().removeprefix("?").split("&")
    for s in segments:
        segment_items = s.partition("=")
        key = segment_items[0]
        sep = segment_items[1]
        value = segment_items[2]

        if key:
            if key in result and isinstance(result[key], list):
                result[key].append(unquote_plus(value))
            elif key in result:
                result[key] = [result[key], unquote_plus(value)]
            else:
                result[key] = unquote_plus(value)

    return result



print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api   "))
print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api?   "))
print(parse_query(""))
print(parse_query("?&abc=?"))
print(parse_query("abc=?"))
print(parse_query("?abc=???&abc=&"))