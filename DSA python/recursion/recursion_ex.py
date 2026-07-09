def eat_mangoes(mangoes):
    # Base Case
    if mangoes == 0:
        print("🥭 No mangoes left. Finished eating!")
        return

    # Work
    print(f"🥭 Ate 1 mango. {mangoes - 1} mango(es) left.")

    # Recursive Call
    eat_mangoes(mangoes - 1)

# Driver Code
eat_mangoes(5)