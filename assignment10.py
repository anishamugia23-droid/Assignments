#1
def make_order(customer, size, *toppings, **extras):

    prices = {
        'small': 10,
        'medium': 15,
        'large': 20
    }

    base_price = prices.get(size, 0)
    toppings_price = len(toppings) * 2
    total_price = base_price + toppings_price

    if extras.get('delivery', False):
        total_price += 5

    print("=" * 32)
    print(f"🧾 შეკვეთის ჩეკი | {customer}")
    print("=" * 32)
    print(f"პიცის ზომა: {size} ({base_price} ₾)")

    print("\nდანამატები:")
    if toppings:
        for topping in toppings:
            print(f"  + {topping} (2 ₾)")
    else:
        print("  - დანამატების გარეშე")

    print("\nდამატებითი პარამეტრები:")
    if extras:
        for key, value in extras.items():
            # მიტანის შემთხვევაში გვერდით ფასსაც მივუწერთ
            if key == 'delivery' and value is True:
                print(f"  * {key}: {value} (+5 ₾)")
            else:
                print(f"  * {key}: {value}")
    else:
        print("  - არ არის მითითებული")

    print("-" * 32)
    print(f"საბოლოო ფასი: {total_price} ₾")
    print("=" * 32 + "\n")

    return total_price

price_1 = make_order('Nino', 'large', 'cheese', 'olives', delivery=True, drink='Cola')


toppings = ['cheese', 'mushrooms', 'ham']
extras = {'delivery': False, 'note': 'No onions'}
price_2 = make_order('Luka', 'medium', *toppings, **extras)




#2
players = [
    {"nick": "ShadowWolf", "level": 42, "wins": 120, "losses": 30},
    {"nick": "PixelQueen", "level": 42, "wins": 95, "losses": 10},
    {"nick": "NoobMaster", "level": 7, "wins": 3, "losses": 40},
    {"nick": "DragonFly", "level": 58, "wins": 200, "losses": 100},
    {"nick": "CatLord", "level": 58, "wins": 150, "losses": 25},
]


leaderboard = sorted(players, key=lambda p: (p["level"], p["wins"]), reverse=True)
print("1. ლიდერბორდი:")
for p in leaderboard:
    print(f"  {p['nick']} — Level: {p['level']}, Wins: {p['wins']}")


most_stable = sorted(
    players,
    key=lambda p: p["wins"] / (p["wins"] + p["losses"]),
    reverse=True
)

print("\n2. ყველაზე სტაბილური მოთამაშეები:")
for p in most_stable:
    win_rate = (p["wins"] / (p["wins"] + p["losses"])) * 100
    print(f"  {p['nick']} — Win Rate: {win_rate:.1f}%")

nick_top = sorted(players, key=lambda p: (len(p["nick"]), p["nick"]))
print("\n3. ნიკების ტოპი:")
for p in nick_top:
    print(f"  {p['nick']} (სიგრძე: {len(p['nick'])})")