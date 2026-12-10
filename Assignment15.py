#1
with open("journal.txt", "a", encoding="utf-8") as file:
    while True:
        entry = input("შეიყვანეთ ჩანაწერი (გასასვლელად - exit): ")

        if entry.strip().lower() == "exit":
            break

        file.write(entry + "\n")


#2
import csv


while True:
    try:
        min_price = float(input("შეიყვანეთ მინიმალური ფასი: "))
        break
    except ValueError:
        print("შეცდომა: გთხოვთ, შეიყვანოთ რიცხვითი მნიშვნელობა!")


with open("products.csv", "r", encoding="utf-8", newline="") as infile, \
        open("filtered_products.csv", "w", encoding="utf-8", newline="") as outfile:
    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)


    writer.writeheader()

    for row in reader:

        if float(row["price"]) > min_price:
            writer.writerow(row)