
def load_data(path):
    with open(path) as file:
        return [x.replace("\n","") for x in file.readlines()]

def all_consistent(columns):
    for col in columns:
        for i in range(len(col)):
            if col[i] != col[0]:
                return False
    return True

def build_columns(columns, s, n):
    for i in range(len(s)):
        c = s[i]
        if c != "?":
            columns[i%n].append(c)
    return columns

def match(substring, barcode, n):
    columns = [[] for _ in range(n)]
    columns = build_columns(columns, substring, n)
    columns = build_columns(columns, barcode, n)
    return all_consistent(columns)

def min_n_to_print(barcode):
    for i in range(1, len(barcode) + 1):
        substring = barcode[:i]
        n = len(substring)
        if match(substring, barcode, n):
            return n

def get_total_instructions(barcodes):
    return sum([min_n_to_print(x) for x in barcodes])

barcodes = load_data("4/input")
print(get_total_instructions(barcodes))                     # Part 1
print(min_n_to_print( "".join([bc for bc in barcodes])))    # Part 2



