from memory_manager import WorkingMemory
memory=WorkingMemory("user-101")
memory.add_message("User","Hi")
memory.add_message("AI","Hello!")
memory.add_message("User","Explain Redis")
messages=memory.get_messages()

print("\nWORKING MEMORY\n")

for msg in messages:
    print(msg)