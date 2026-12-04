def render_receipt(items: list[dict]) -> str:
    header = f"{'Item':<20} {'Qty':<4} {'Price':<12}"
    underline = '-' * 36
    total = 0
    rows = []
    for item in items:
        name = item["name"] if len(item['name']) <= 20 else item['name'][0:19] + "…"
        product_price = item['price'] * item['qty']
        total += product_price
        rows.append(f"{name:<20} {item['qty']:<4} {product_price:<12,.2f}")

    footer = f"{"TOTAL":<26} {total:<12}"
    result = header + "\n" + underline + "\n" + '\n'.join(rows) + '\n' + underline + '\n' + footer

    return result


print(render_receipt([{"name":"Mechanical Keyboard","qty":1,"price":8500}, {"name":"USB-C Cable (2 meter, braided)","qty":3,"price":450.5}, {"name":"Mouse","qty":2,"price":1200}]))