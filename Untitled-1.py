# run_jobs(["ok", "ok", "fatal", "ok"]) -> "aborted at job 3"
# run_jobs(["ok", "ok"])                -> "all 2 jobs done"
# run_jobs([])                          -> "all 0 jobs done"

def run_jobs(jobs: list[str]) -> str:
    i = 0
    result = "";
    for i, job in enumerate(jobs, start=1):
        if job == "fatal":
            result = f"aborted at job {i}"
            break
    else:
        result = f"all {i} jobs done"
    return result;


# print(run_jobs(["ok", "ok", "fatal", "ok"]))
# print(run_jobs(["ok", "ok", "error"]))
# print(run_jobs([]))

import copy
def remove_inactive(users) -> list[dict]:
    user_list = []
    for u in users:
        if u["active"]:
            user_list.append(u)
    return user_list;

#print(remove_inactive([{"name": "priom", "active": False}, {"name": "protap", "active": False}]))
#print(remove_inactive([{"name": "priom", "active": False}, {"name": "protap", "active": True}]))

def deactivate_in_place(users) -> None:
    leng = len(users)
    i = 0
    while i < leng:
        if not users[i]["active"]:
            users.remove(users[i])
            leng -= 1
        else:
            i += 1

users = [{"name": "priom", "active": False}, {"name": "protap", "active": False}, {"name": "protap", "active": True}]
users = [{"name": "priom", "active": True}, {"name": "protap", "active": True}, {"name": "protap", "active": True}]
users = [{"name": "priom", "active": False}]
#users = []
#deactivate_in_place(users)
#print(users)

class EventType:
    ORDER_CREATED = "order.created"
    ORDER_CANCELLED = "order.cancelled"
    ORDER_REFUNDED = "order.refunded"
    USER_SIGNUP = "user.signup"


def route(event: dict) -> str:
    match event:
        case {"type": EventName, "id": int(oid)}:
            match EventName:
                case EventType.ORDER_CREATED:
                    if event["total"] > 0:
                        print(f"create order {oid}")
                    else:
                        print("invalid total")
                case otype if otype == EventType.ORDER_REFUNDED or otype == EventType.ORDER_CANCELLED:
                    print(f"cancel order {oid}")
                case EventType.USER_SIGNUP:
                    if "email" in event and isinstance(event["email"], str): print(f"welcome {event["email"]}")
                case otype if EventName.lower().startswith("test."):
                    print("ignored")
                case _:
                    print("unknown event")
        case otype if "type" in event and event["type"].lower().startswith("test."):
            print("ignored")
        case _:
            print("unknown event")

def route(event: dict) -> str:
    match event:
        case {
            "type": EventType.ORDER_CREATED,
            "id": int(order_id),
            "total": int() | float() as total
        }:
            return f"create order {order_id}" if total > 0 else f"invalid total"
        case {"type": EventType.ORDER_CANCELLED | EventType.ORDER_REFUNDED, "id": int() as order_id}:
            return f"cancel order {order_id}"
        case {"type": EventType.USER_SIGNUP, "email": str() as email}:
            return f"welcome {email}"
        case {"type": str() as kind} if kind.lower().startswith("test."):
            return f"ignored"
        case _:
            return "unknown event"


print(route({"type": "order.created", "id": 7, "total": 99.5}))  #-> "create order 7"
print(route({"type": "order.created", "id": 7, "total": 0}))     #-> "invalid total"
print(route({"type": "order.refunded", "id": 9}))                #-> "cancel order 9"
print(route({"type": "test.ping", "id": 10}))                              #-> "ignored"
print(route({"type": "test.ping"}))                              #-> "ignored"
print(route({"type": "order.created", "id": "7", "total": 5}))   #-> "unknown event"
print(route({}))                                                 #-> "unknown event"