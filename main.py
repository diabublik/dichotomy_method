import math


def foo(x):
    return 2 * math.log(x) + 2 * x - 3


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


def main():
    eps = 0.001

    left_edge1 = 1
    right_edge1 = 2

    print(f"x_1 = {Root1(eps, left_edge1, right_edge1)}")


if __name__ == "__main__":
    main()


#x_1 = 1.2646484375