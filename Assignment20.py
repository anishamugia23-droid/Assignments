#1
import json

def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"შეცდომა: ფაილი '{path}' დაზიანებულია ან არასწორი JSON ფორმატისაა.")
        return []



students = [
    {"first_name": "ნიკა", "last_name": "ბერიძე", "grades": [90, 85, 88]},
    {"first_name": "ანა", "last_name": "კვარაცხელია", "grades": [100, 95, 98]},
    {"first_name": "გიორგი", "last_name": "მაისურაძე", "grades": [70, 80, 75]},
]

with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)


loaded_students = load_json("students.json")
for student in loaded_students:
    grades = student["grades"]
    avg = sum(grades) / len(grades) if grades else 0
    print(f"{student['first_name']} {student['last_name']}: საშუალო ქულა = {avg:.2f}")


missing_data = load_json("does_not_exist.json")
print("არარსებული ფაილი:", missing_data)  # []


with open("broken.json", "w", encoding="utf-8") as f:
    f.write('[\n    {\n        "first_name": "ნიკა",\n        "last_name":')

broken_data = load_json("broken.json")
print("დაზიანებული ფაილი:", broken_data)  # []



#2
import json
from datetime import datetime, date


class CustomSerializer(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        if isinstance(obj, set):
            return sorted(obj)
        return super().default(obj)


# შემოწმება ლექსიკონზე სამივე ტიპით
data = {
    "created": datetime(2026, 12, 16, 20, 37, 3),
    "birthday": date(1999, 5, 17),
    "tags": {"python", "json", "backend"},
}

print(json.dumps(data, cls=CustomSerializer))
# {"created": "2026-12-16T20:37:03", "birthday": "1999-05-17", "tags": ["backend", "json", "python"]}

# შეკვეთის შენახვა orders.json ფაილში
order = {
    "id": 101,
    "created_at": datetime(2026, 12, 16, 20, 37, 3),
    "items": {"milk", "bread", "apple"},
    "total": 12.5,
}

with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(order, f, cls=CustomSerializer, ensure_ascii=False, indent=4)



#3
import json
from datetime import datetime


def parse_dates_hook(obj):
    for key, value in obj.items():
        if key.endswith("_at") and isinstance(value, str):
            try:
                obj[key] = datetime.fromisoformat(value)
            except ValueError:
                pass
    return obj


# მე-2 ამოცანაში შენახული orders.json-ის წაკითხვა
with open("orders.json", "r", encoding="utf-8") as f:
    loaded_order = json.load(f, object_hook=parse_dates_hook)

print(loaded_order)
print(type(loaded_order["created_at"]))



#5
import json
from dataclasses import dataclass, asdict


@dataclass
class Course:
    title: str
    credits: int


@dataclass
class Teacher:
    name: str
    courses: list[Course]


# Teacher ობიექტის შექმნა და JSON-ში გადაყვანა
teacher = Teacher(
    name="მარიამ ჯავახიშვილი",
    courses=[
        Course(title="Python", credits=6),
        Course(title="Databases", credits=5),
    ],
)

teacher_json = json.dumps(asdict(teacher), ensure_ascii=False)
print(teacher_json)
# {"name": "მარიამ ჯავახიშვილი", "courses": [{"title": "Python", "credits": 6}, {"title": "Databases", "credits": 5}]}

# JSON-იდან უკან აწყობა ჩადგმული Course ობიექტებით
raw_data = json.loads(teacher_json)
rebuilt_teacher = Teacher(
    name=raw_data["name"],
    courses=[Course(title=c["title"], credits=c["credits"]) for c in raw_data["courses"]],
)

print(rebuilt_teacher)
