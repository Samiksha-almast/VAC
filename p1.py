def insertZeroAfterEveryElement(arr: List[int]) -> List[int]:
    result = []

    for i in arr:
        result.append(i)
        result.append(0)

    return result[:len(arr)]