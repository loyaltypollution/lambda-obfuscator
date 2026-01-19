target = 5
i = 0
j = 0
m = 0
print((lambda f: (lambda x: f(lambda *y: x(x)(*y)))(lambda x: f(lambda *y:
    x(x)(*y))))(lambda binarysearch: lambda arr: (lambda s, d: s(lambda n:
    n(lambda x, y: x, (i := 0)), lambda n: n(lambda x, y: y, d)))(lambda x,
    y: x, None)(lambda s, d: s(lambda n: n(lambda x, y: x, (j := len(arr) -
    1)), lambda n: n(lambda x, y: y, d)))((lambda f: (lambda x: f(lambda *y:
    x(x)(*y)))(lambda x: f(lambda *y: x(x)(*y))))(lambda loop: lambda s, d:
    s(((lambda x, y: x) if i < j else lambda x, y: y)(lambda : (lambda s, d:
    s(lambda n: n(lambda x, y: x, (m := (i + j) // 2)), lambda n: n(lambda
    x, y: y, d)))(lambda x, y: x, None)(lambda s, d: s(((lambda x, y: x) if
    arr[m] < target else lambda x, y: y)((lambda s, d: s(lambda n: n(lambda
    x, y: x, (i := m + 1)), lambda n: n(lambda x, y: y, d)))(lambda x, y: x,
    None), (lambda s, d: s(lambda n: n(lambda x, y: x, (j := m)), lambda n:
    n(lambda x, y: y, d)))(lambda x, y: x, None)), lambda n: n(lambda x, y:
    y, d)))(lambda s, d: loop(s, d)), lambda : lambda n: n(lambda x, y: x,
    d))(), lambda n: n(lambda x, y: y, d))))(lambda s, d: s(lambda n: n(lambda
    x, y: y, i), lambda n: n(lambda x, y: y, d)))(lambda cond, k: cond(None,
    k)))([3, 4, 5, 5, 5, 5, 6, 7, 8, 8]))
