# import math

# n, m = map(int, input().split())
# mid_pat = 1
# i = 0

# while i < n:
#     # width of the central block on this row
#     stop = 7 if i == n // 2 else mid_pat * 3

#     j = 0
#     while j < m:
#         left = (m - stop) // 2  # starting column of the block
#         if j == left:
#             if i == n // 2:
#                 print("WELCOME", end="")
#                 mid_pat -= 2
#             else:
#                 print(".|." * mid_pat, end="")
#             j += stop  # jump past the block we just printed
#         else:
#             print("-", end="")
#             j += 1

#     print()  # newline for the row

#     # update pattern width as we move down the rows
#     if i < n // 2:
#         mid_pat += 2
#     elif i > n // 2:
#         mid_pat -= 2

#     i += 1  # <-- always advance to the next row


# take both inputs
n, m = map(int, input().split())

for r in range(n // 2):
    print(('.|.' * (2*r + 1)).center(m, '-'))

print('WELCOME'.center(m, '-'))

for r in range(n // 2 - 1, -1, -1):
    print(('.|.' * (2*r + 1)).center(m, '-'))
