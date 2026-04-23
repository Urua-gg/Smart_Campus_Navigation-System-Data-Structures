# SMART CAMPUS SYSTEM (UPGRADED)

# Features:
# 1. Student Queue (FIFO)
# 2. Serve Student
# 3. Undo Last Action (Stack)
# 4. Display Queue
# 5. Campus Graph and The Shortest Path (BFS)
# 6. Display Campus Structure

from collections import deque

# DATA STRUCTURES

class SmartCampus:
    def __init__(self):
        # Queue for students waiting
        self.queue = deque()

        # Stack for undo actions
        self.undo_stack = []

        # Served students history
        self.served = []

        # Campus graph 
        self.graph = {
            "Gate": ["Library", "Admin"],
            "Library": ["Gate", "Lab"],
            "Admin": ["Gate", "Cafeteria"],
            "Lab": ["Library", "Hostel"],
            "Cafeteria": ["Admin"],
            "Hostel": ["Lab"]
        }

    # STUDENT QUEUE OPERATIONS

    def add_student(self):
        name = input("Enter student name: ")
        self.queue.append(name)
        self.undo_stack.append(("add", name))
        print(f"{name} added to queue.")

    def serve_student(self):
        if self.queue:
            student = self.queue.popleft()
            self.served.append(student)
            self.undo_stack.append(("serve", student))
            print(f"{student} served.")
        else:
            print("Queue is empty.")

    def display_queue(self):
        print("Queue:", list(self.queue))

    # UNDO FUNCTION
    

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo.")
            return

        action, student = self.undo_stack.pop()

        if action == "add":
            # remove last added
            if student in self.queue:
                self.queue.remove(student)
            print(f"Undo add: {student} removed from queue.")

        elif action == "serve":
            # put back to front of queue
            self.queue.appendleft(student)
            if student in self.served:
                self.served.remove(student)
            print(f"Undo serve: {student} returned to queue.")

    # CAMPUS GRAPH

    def display_campus(self):
        print("\nCampus Structure:")
        for node, edges in self.graph.items():
            print(f"{node} -> {edges}")

    def shortest_path(self):
        start = input("Enter start location: ")
        end = input("Enter destination: ")

        if start not in self.graph or end not in self.graph:
            print("Invalid locations.")
            return

        queue = deque([[start]])
        visited = set()

        while queue:
            path = queue.popleft()
            node = path[-1]

            if node == end:
                print("Shortest path:", " -> ".join(path))
                return

            if node not in visited:
                visited.add(node)
                for neighbor in self.graph[node]:
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.append(new_path)

        print("No path found.")


# MAIN MENU

def main():
    system = SmartCampus()

    while True:
        print("\n=== SMART CAMPUS SYSTEM ===")
        print("1. Add student to queue")
        print("2. Serve student")
        print("3. Display queue")
        print("4. Undo last action")
        print("5. Find shortest path")
        print("6. Display campus structure")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.serve_student()
        elif choice == "3":
            system.display_queue()
        elif choice == "4":
            system.undo()
        elif choice == "5":
            system.shortest_path()
        elif choice == "6":
            system.display_campus()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
