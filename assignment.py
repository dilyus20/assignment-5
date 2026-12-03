def read_amount(text):
    text=text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    
    number=int(text)
    if number < 1 or number > 10:
        raise ValueError("amount must be from 1 to 10")
    return number


def sell(stock, title, amount):
    copies = stock[title]
    if amount > copies:
        raise ValueError(f"only {copies} left")
    stock[title] = copies - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'title: amount'")
    title, amount = line.split(":")
    title = title.strip().lower()
    amount = read_amount(amount)
    sell(stock, title, amount)
    return (title, amount)


stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
sold={}
accepted = 0
rejected = 0
while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == 'done':
        break

    try:
        title, amount = handle_line(stock, sale)
    except ValueError as error:
        print(f"{sale} -> {error}")
        rejected += 1
    except KeyError as error:
        print(f"{sale} -> unknown book {error}")
        rejected += 1
    else:
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")


if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for title, copies in sold.items():
        print(f"  {title}: {copies}")

    best_seller = None
    best_seller_count = -1
    for title, count in sold.items():
        if count > best_seller_count:
            best_seller_count = count
            best_seller = title
    print(f'Best seller: {best_seller} ({best_seller_count} copies)')

out_of_stock = []
for title, count in stock.items():
    if count == 0:
        out_of_stock.append(title)

if not out_of_stock:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")