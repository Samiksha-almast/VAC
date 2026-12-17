def countFrequency(arr: List[int]) -> List[int]:
    freq = [0] * 101

    for i in arr:
        index = i - 900
        freq[index] += 1

    return freq