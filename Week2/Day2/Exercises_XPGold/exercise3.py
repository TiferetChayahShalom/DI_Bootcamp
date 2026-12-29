import random


def throw_dice():
    return random.randint(1, 6)


def throw_until_doubles():
    throws = 0

    while True:
        dice1 = throw_dice()
        dice2 = throw_dice()

        throws += 1

        print(f"Dice: ({dice1}, {dice2})")

        if dice1 == dice2:
            break

    return throws


def main():
    results = []

    for i in range(100):
        throws = throw_until_doubles()
        results.append(throws)

    total_throws = sum(results)
    average_throws = total_throws / len(results)

    print("\nResults after 100 doubles:")
    print(f"Total throws: {total_throws}")
    print(f"Average throws to reach doubles: {average_throws:.2f}")


main()
