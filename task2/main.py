from models import Dog, Cat

def main():
    animals = [
        Dog("Max", 3, "Brown"),
        Cat("Bella", 5, "Striped")
    ]
    
    for a in animals:
        print(f"{a}: {a.make_sound()}")

if __name__ == "__main__":
    main()