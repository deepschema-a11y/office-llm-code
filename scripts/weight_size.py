"""weight_size.py - approximate size of model weights."""
def gigabytes(parameters_billion, bits, overhead=1.1):
    return parameters_billion * bits / 8 * overhead

if __name__ == "__main__":
    for bits in (16, 8, 4):
        print(bits, "bit:", round(gigabytes(27, bits), 1), "GB")
