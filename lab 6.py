#STUDENT ID: 2570471
#d1: 1
#d2: 7
#k = (1 + 7) % 4 + 2 = 2
#shift = 1 - 7 = -6
#rows_keep = (1 % 2) + 2 = 3








def main():
    d1 = 1
    d2 = 7
    k = 2
    shift = -6
    rows_keep = 3








    #ORIGINAL TEMPERATURES
    #prints full matrix
    matrix = [
        [5, 10, 15, 25],
        [30, 35, 40, 45],
        [50, 55, 60, 65],
        [70, 75, 80, 85]
    ]
    print("Original temperatures:", matrix)
    #prints one specific element
    specific_element = matrix[2][2]
    print("Specific element:", specific_element)
    #prints the first two rows
    sub_matrix = matrix[:2]
    print("First two rows:", sub_matrix)
    #prints the first column
    sub_array = [row[:1] for row in matrix[:3]]
    print("First column:", sub_array)
    #2x2 sub-array from the upper-left corner
    sub_array = [row[:2] for row in matrix[:2]]
    print("2x2 array from upper-left corner:", sub_array)








    #MODIFIED TEMPERATURES
    number_rows = d1 % len(matrix)
    number_col = d2 % len(matrix[0])
    #added shift value
    for i in range (len(matrix[number_rows])):
        matrix[number_rows][i] += shift
    #colum mutliplied by k
    for j in range (len(matrix[number_col])):
        matrix[j][number_col] *= k
    print("Modified matrix:", matrix)
    sub_array = [row[:k] for row in matrix[:rows_keep]]
    print("Sub-array using first rows_keep rows and first k columns:")
    for row in sub_array:
        print(row)
main()
