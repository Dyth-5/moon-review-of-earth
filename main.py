import os

TEXT = (
    "Earth: lovely oceans, dramatic weather, residents keep throwing "
    "metal at me. 4 billion years in, still not bored. Would orbit again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
