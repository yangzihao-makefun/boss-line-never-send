import os

# Boss-line entry: the email you draft at midnight and delete
# at dawn. Enthusiasm attached as requested; the deadline,
# meanwhile, is doing parkour across the calendar.
# Revision: attached enthusiasm, parkour deadline.
# Sent version will say "sounds good, thanks" instead.
# The draft folder knows the truth about both of us.
LINE = (
    "Per my last email, I have attached the enthusiasm you "
    "requested; the actual deadline is still doing parkour "
    "in my calendar."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
