// Draws a diamond of asterisks with height 9

let height = 9
for i in 0..<height {
    let spaces = String(repeating: " ", count: abs((height / 2) - i))
    let asterisks = String(repeating: "*", count: height - abs((height / 2) - i) * 2)
    print(spaces + asterisks)
}
