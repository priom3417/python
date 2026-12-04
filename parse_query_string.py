# "?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api"
# → {'page': '2', 'tags': ['py', 'web', 'api'], 'q': 'hello world!', 'flag': ''}
# ""  → {}

from urllib.parse import unquote_plus

def parse_query(qs: str) -> dict:

    result = dict()
    segments = qs.strip().removeprefix("?").split("&")
    for s in segments:
        segment_items = s.partition("=")
        if segment_items[1] and segment_items[0]:
            if segment_items[0] in result : result[segment_items[0]].append(unquote_plus(segment_items[2]))
            else:
                result[segment_items[0]] = [unquote_plus(segment_items[2])]

    return result



print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api   "))
print(parse_query("    ?page=2&tags=py&tags=web&q=hello+world%21&flag&&=x&tags=api?   "))
print(parse_query(""))
print(parse_query("?&abc=?"))
print(parse_query("abc=?"))
print(parse_query("?abc=???&abc=&"))