def hidden(matrix, n):
    result = []
    i = 0
    for row in matrix:
        for letter in row:
            if i % n == 0:
                result.append(letter)    
            i += 1
    return ''.join(result)            



matrix_1 = (
    ('u','e','r','e', ' ', 'e'),
    ('d', 'z', 'o', 'b', 'i', 'v'),
    ('n',),
    ('w', 'g', 'q', ' ', '5', 'g', 'w'),
    ('r',),
    ('y', 'e'),
    ('u', 'a', 'u', 't')
)

print (hidden(matrix_1, 2))
#assert hidden(matrix_1, 2) == 'ur doing great'
#assert hidden(matrix_1, 3) == 'uedbnqgya'
#assert hidden(matrix_1, 525600) == 'u'
#assert hidden(matrix_1, 1) == 'uere edzobivnwgq 5gwryeuaut'

#matrix_2 = (
#    ('💜',),
#)
#assert hidden(matrix_2, 17) == '💜'
#assert hidden(matrix_2, 1) == '💜'

#print("All tests passed! Discuss time and space complexity if time remains!")

