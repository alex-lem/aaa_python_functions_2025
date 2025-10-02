# Анонимные функции



def list_lambda_factory():
    lambda_list = []
    for i in range(3):
        def f(i):
            i()
        lambda_list.append(f(i))

    return lambda_list


if __name__ == '__main__':
    lambda_list = list_lambda_factory()

    for f in lambda_list:
        print(f())

