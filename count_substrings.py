def count_substring(string, sub_string):
    sub_len = len(sub_string)
    cnt = 0
    for i in range(0, len(string) - sub_len + 1):
        if string[i : i + sub_len] == sub_string:
            print(string[i : i + sub_len])
            cnt += 1
    return cnt

string = input()
sub_string = input()
print(count_substring(string, sub_string))
