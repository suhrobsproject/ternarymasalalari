# 1 - masala

# a = lambda x, y: x + y
# print(a(10,11))


# 2 - masala

# a = lambda x: x**2
# print(a(10))


# 3 - masala

# a = lambda x: "juft" if x % 2 == 0 else "toq"
# print(a(10))


# 4 - masala

# a = lambda x: len(x)
# print(a('salom'))


# 5- masala

# a = lambda x: f"Salom {x}"
# print(a('Jahon'))


# 6 - masala

# b = [1,4,5,7,12,6,7879,45]
# a = lambda x: sorted(x)

# print(a(b))


# 7 - masala


# b = [70,41,53,75,92,66,78,79,45]
# a = lambda x: sorted(x)

# print(a(b))



# 8 - masala

# a = ['suhrob', 'ilhomjon', 'mirzaali', 'jahon']
# b = lambda x: sorted(x, key=len)

# print(b(a))


# 9 - masala

# a = [(3, 6), (1, 3), (5, 9)]
# b = lambda x: sorted(x, key=lambda i: i[1])

# print(b(a))

# 10 - masala


# a = {'olma': 5000, 'anor': 6000, 'banan': 1500}
# b = lambda x : dict(sorted(x.items(), key=lambda i: i[1]))

# print(b(a))


# 11 - masala


# b = [70,41,53,75,92,66,78,79,45]
# a = lambda x: sorted(x)

# print(a(b))


# 12 - masala

# b = [70,41,53,75,92,66,78,79,45]
# a = lambda x: sorted(x, key=lambda i: i%10)

# print(a(b))


# 13 - masala


# a = {'desktop': 12345342, 'downloads': 6012300, 'music': 456234}
# b = lambda x : dict(sorted(x.items(), key=lambda i: i[1], reverse=True))

# print(b(a))


# 14 - masala

# a = [['sardor', 21, 70], ['jahon', 16, 98], ['suhrob', 16, 76]]

# b = lambda x: sorted(x, key=lambda i: i[1] if i[1] > i[2] else i[2])
# print(b(a))



# 15 - masala


# odamlar = [
#     "John Smith",
#     "Emily Watson",
#     "Oliver Brown",
#     "Jessica Taylor",
#     "William Davies"]

# a = lambda x: sorted(x, key=lambda i: i[-1])
# print(a(odamlar))


# 16 - masala

# a = [1,2,3,4,5,6,7]
# print(list(map(lambda x: x**3, a)))


# 17 - masala

# a = ['suhrob', 'ilhomjon', 'mirzaali', 'jahon']
# b = lambda x: sorted(x, key=len, reverse=True)

# print(b(a))



# 18 - masala

# mah = ['olma', 'anor', 'banan', 'kiwi', 'apelsin']
# b = lambda x: sorted(x)

# print(b(mah))


# 19 - masala

# text = 'Salom mening ismim Suhrob va men NTda oqiman'
# a = lambda x: sorted(x.split(), key=len)

# print(a(text))


# 20 - masala


b = [70,41,53,75,92,66,78,79,45]

a = lambda x: {'Max': max(x), 'Min' : min(x)}

print(a(b))