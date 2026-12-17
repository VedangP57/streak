// Multiplies two 3x3 matrices and prints the result

let matrix1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

let matrix2 = [
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
]

let result = multiplyMatrices(matrix1, matrix2)

print("Result of matrix multiplication:")
for row in result {
    print(row.map { String($0) }.joined(separator: " "))
}

func multiplyMatrices(_ a: [[Int]], _ b: [[Int]]) -> [[Int]] {
    var result = Array(repeating: Array(repeating: 0, count: a.count), count: b[0].count)
    for i in 0..<a.count {
        for j in 0..<b[0].count {
            for k in 0..<b.count {
                result[i][j] += a[i][k] * b[k][j]
            }
        }
    }
    return result
}
