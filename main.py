import math


def foo(x):
    return 5 * x - 6 * math.log(x) - 7


def Root1(eps, left_edge1, right_edge1):
    middle = (left_edge1 + right_edge1) / 2

    while (middle - left_edge1 > eps) or (right_edge1 - middle > eps):
        middle = (left_edge1 + right_edge1) / 2

        f_l = foo(left_edge1)
        f_m = foo(middle)
        f_r = foo(right_edge1)

        if (math.copysign(1, f_l) != math.copysign(1, f_m)): # выбираем левую часть
            right_edge1 = middle
        else: # выбираем правую часть
            left_edge1 = middle
    
    return middle


def Root2(eps, left_edge2, right_edge2):
    middle = (left_edge2 + right_edge2) / 2

    while (middle - left_edge2 > eps) or (right_edge2 - middle > eps):
        middle = (left_edge2 + right_edge2) / 2

        f_l = foo(left_edge2)
        f_m = foo(middle)
        f_r = foo(right_edge2)

        if (math.copysign(1, f_l) != math.copysign(1, f_m)): # выбираем левую часть
            right_edge2 = middle
        else: # выбираем правую часть
            left_edge2 = middle
    
    return middle


def main():
    eps = 0.01

    left_edge1 = 0.1
    right_edge1 = 1

    left_edge2 = 2
    right_edge2 = 3

    print(f"x_1 = {Root1(eps, left_edge1, right_edge1)}")
    print(f"x_2 = {Root2(eps, left_edge2, right_edge2)}")


if __name__ == "__main__":
    main()