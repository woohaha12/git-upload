def BuildGST(pattern, suffix, GST):

    m = len(pattern)

    suffix[m-1] = m
    g = m-1

    for i in range(m-2, -1, -1):
        if i > g and suffix[i+m-1-f] < i-g:
            suffix[i] = suffix[i+m-1-f]

        else:
            if i < g:
                g = i

            f = i

            while g >= 0 and pattern[g] == pattern[g+m-1-f]:
                g -= 1

            suffix[i] = f-g

    for i in range(0, m, 1):
        GST[i] = m

    j = 0

    for i in range(m-1, -1, -1):
        if suffix[i] == i+1:
            while j < m-1-i:
                if GST[j] == m:
                    GST[j] = m-1-i
                j += 1

    for i in range(0, m-1, 1):
        GST[m-1-suffix[i]] = m-1-i


pattern = "BABAB"
m = len(pattern)

suffix = [0] * m
GST = [0] * m

BuildGST(pattern, suffix, GST)

print("Suffix:", suffix)
print("GST:", GST)