from pathlib import Path


def solve(text: str) -> int:
    lines = text.splitlines()
    # Parse the lines, then apply the puzzle rules.
    values = {}
    for line in lines:
        print(line)
        if line in values:
            values[line]+=1;
        else:
            values[line]=1;
    
    values_list = sorted(values.items(), key=lambda pair: pair[1], reverse=True)
    print(values_list)

    return int(values_list[0][0]) * int(values_list[1][0]) * int(values_list[2][0])


if __name__ == "__main__":
    # example = Path("example.txt").read_text()
    # print("Example:", solve(example))

    # Once the example matches, uncomment these lines.
    text = Path("input.txt").read_text()
    print("Answer:", solve(text))