
class ComplaintManager:
    def __init__(self):
        self.complaint_count = 0

    def generate_complaint_id(self):
        self.complaint_count += 1
        complaint_id = f"CMP{self.complaint_count:03d}"
        return complaint_id

manager = ComplaintManager()

print(manager.generate_complaint_id())
print(manager.generate_complaint_id())
print(manager.generate_complaint_id())


class ComplaintManager:

    categories = [
        "Academic Issues",
        "Fee Issues",
        "Hostel Issues",
        "Transport Issues",
        "IT / Computer Lab Issues",
        "Teacher Related Issues",
        "Other Issues"
    ]

    def select_category(self):
        print("Select Complaint Category:")

        for i, category in enumerate(self.categories, 1):
            print(i, category)

        choice = int(input("Enter your choice: "))

        if 1 <= choice <= len(self.categories):
            return self.categories[choice - 1]
        else:
            return "Invalid Category"

manager = ComplaintManager()

selected = manager.select_category()

print("Selected Category:", selected)