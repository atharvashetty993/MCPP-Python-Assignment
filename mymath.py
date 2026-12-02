# Mathematical Functions Module

def factorial(n):
    if n < 0:
        raise ValueError("Negative numbers are not allowed.")

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_num = int(str(abs(n))[::-1])
    return sign * reversed_num