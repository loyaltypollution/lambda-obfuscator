xx = 0
print((lambda f: (lambda x: f(lambda *y: x(x)(*y)))(lambda x: f(lambda *y:
    x(x)(*y))))(lambda fibo: lambda xx, y: (lambda f: (lambda x: f(lambda *
    y: x(x)(*y)))(lambda x: f(lambda *y: x(x)(*y))))(lambda loop: lambda s,
    d: s(((lambda x, y: x) if input() != 'yes' else lambda x, y: y)(lambda :
    (lambda s, d: s(lambda n: n(lambda x, y: x, print('YES PLEASE')), lambda
    n: n(lambda x, y: y, d)))(lambda x, y: x, None)(lambda s, d: loop(s, d)
    ), lambda : lambda n: n(lambda x, y: x, d))(), lambda n: n(lambda x, y:
    y, d)))(lambda x, y: x, None)(lambda s, d: s(lambda n: n(lambda x, y: y,
    123), lambda n: n(lambda x, y: y, d)))(lambda cond, k: cond(None, k)))(
    -12, 1))
