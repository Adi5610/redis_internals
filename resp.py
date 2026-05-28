

def readSimpleString(data):

    pos = 1
    for char in data:
        if char == '\r':
            pos += 1

    return str(data[1:pos])


def readError(data):
    pass


def readBulkString(data, size, position):

    s = []
    for i in range(int(size)):

        len_Str = int(data[position])
        s.append(data[position+3:position+len_Str+3])
        position += len_Str+6

    return ' '.join(s)



def readArray(data):

    pos = 1

    array_count = data[pos]
    pos += 4

    return readBulkString(data, array_count, pos)


def readInt64(data):
    pass


def decodeOne(data : bytes):

    data = data.decode()
    print("byte message is ", data)
    if len(data) == 0:
        return None
    match (data[0]):
        case '+':
            return readSimpleString(data)
        case '-':
            return readError(data)
        case ':':
            return readInt64(data)
        case '$':
            return readBulkString(data)
        case '*':
            return readArray(data)
        case _:
            return None
